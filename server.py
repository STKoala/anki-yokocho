#!/usr/bin/env python3
"""
Loci Life — Local Static Server + CORS-Free DeepSeek / OpenAI-Compatible Proxy.
Zero external dependencies (Python 3 standard library only).

Usage:
  python3 server.py
  # Optional: pre-configure key via env var
  DEEPSEEK_API_KEY="sk-..." python3 server.py
"""
import http.server
import json
import os
import socketserver
import urllib.error
import urllib.request

PORT = int(os.environ.get("PORT", "8787"))
HOST = "127.0.0.1"
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))


class LociHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def _send_json(self, status: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/config-status":
            has_env_key = bool(os.environ.get("DEEPSEEK_API_KEY", "").strip())
            self._send_json(200, {
                "proxy": True,
                "hasEnvDeepSeekKey": has_env_key,
                "defaultBaseUrl": "https://api.deepseek.com/chat/completions",
                "defaultModel": "deepseek-chat",
            })
            return
        super().do_GET()

    def do_POST(self):
        if self.path != "/api/chat":
            self._send_json(404, {"error": "Not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length)
            req_data = json.loads(raw.decode("utf-8"))
        except Exception as exc:
            self._send_json(400, {"error": f"Invalid JSON body: {exc}"})
            return

        api_url = (req_data.get("apiUrl") or "https://api.deepseek.com/chat/completions").strip()
        api_key = (req_data.get("apiKey") or os.environ.get("DEEPSEEK_API_KEY") or "").strip()
        model = (req_data.get("model") or "deepseek-chat").strip()
        messages = req_data.get("messages") or []
        temperature = req_data.get("temperature", 0.75)
        use_json_mode = req_data.get("jsonMode", True)

        if not api_key and "localhost" not in api_url and "127.0.0.1" not in api_url:
            self._send_json(401, {"error": "Missing API Key. Please configure your DeepSeek API Key."})
            return

        upstream_body = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": 520,
        }
        if use_json_mode and "reasoner" not in model.lower():
            upstream_body["response_format"] = {"type": "json_object"}

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"

        req = urllib.request.Request(
            api_url,
            data=json.dumps(upstream_body, ensure_ascii=False).encode("utf-8"),
            headers=headers,
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=35) as resp:
                resp_text = resp.read().decode("utf-8", errors="replace")
                data = json.loads(resp_text)
                self._send_json(200, data)
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            try:
                parsed = json.loads(err_body)
                msg = parsed.get("error", {}).get("message") or err_body
            except Exception:
                msg = err_body or str(e)
            self._send_json(e.code, {"error": f"Upstream API error ({e.code}): {msg}"})
        except Exception as e:
            self._send_json(502, {"error": f"Proxy connection error: {e}"})


class ReusableTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    with ReusableTCPServer((HOST, PORT), LociHandler) as httpd:
        print(f"Loci Life server running at http://{HOST}:{PORT}/ (DeepSeek proxy enabled)")
        httpd.serve_forever()
