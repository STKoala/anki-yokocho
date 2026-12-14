<div align="center">

# 東京・灯火横丁 (Anki Yokocho)

**仅 ~65 KB (gzip) · 零外部框架 · 纯 WebGL2 HD-2D 东京雨夜日语生活沙盒 × 全员像素 AI NPC × AnkiConnect 实时联动**

*A zero-dependency WebGL2 HD-2D rainy Tokyo backstreet (~65 KB gzipped) for immersive Japanese learning — featuring 7 custom pixel-art DeepSeek AI NPCs, 30 interactive everyday items, inline phrasing coaching, and real-time AnkiConnect SRS sync.*

![Core Size](https://img.shields.io/badge/core-~65KB%20gzip-ff9ec2)
![Zero Dependencies](https://img.shields.io/badge/deps-zero%20frameworks-67e8f9)
![WebGL2 HD-2D](https://img.shields.io/badge/renderer-WebGL2%20HD--2D-a78bfa)
![DeepSeek SSE](https://img.shields.io/badge/AI-DeepSeek%20SSE%20%2F%20Ollama-5ee2a0)
![License](https://img.shields.io/badge/license-MIT-f7b267)

</div>

---

![全员 7 位 HD-2D 像素角色](docs/cast-pixel.png)

![花音对话与边聊边纠偏](docs/preview-kanon.png)

![24H 便利店与美咲像素立绘](docs/preview-konbini.png)

---

## ✨ 为什么做这个？

传统背单词软件大多是「孤立卡片 + 机械翻面」。**東京・灯火横丁** 尝试把你的 Anki 日语词库直接放进一条下着细雨的东京深夜商店街：

- 走进 **24H 便利店**，从冷柜拿一盒炸鸡便当放进微波炉加热，再拿去收银台用日语敬语找美咲结账；
- 走进 **灯火拉面屋** 找源さん点一碗硬面（`硬め`）盐味拉面，或在 **纯喫茶 琥珀** 找蓮点虹吸咖啡与昭和硬布丁；
- 路过 **朱红石桥** 时顺手把蜜瓜汽水递给看板娘 **花音**，或去 **樱花小社** 摇铃、撸黑猫、找 **ユキ** 聊旧文库本；
- 只要你在自由日语对话中**自然用出 Anki 目标词**，就会当场触发 NPC 的 `^ ^` 开心立绘与星光庆祝，并自动向桌面版 AnkiConnect 回写 `Good` 评分，同时在气泡下方附带轻量「更自然的说法」微调提示。

---

## 🌟 核心特性 (Highlights)

### 1. 极致轻量的 HD-2D 纯程序化世界（核心仅 ~65 KB gzip）
| 文件 | 体积 | 说明 |
| :--- | :---: | :--- |
| [index.html](index.html) | **~57.5 KB** (gzip) | 全部 WebGL2 3D 场景、GLSL 着色器、Canvas 招牌图集、交互逻辑、FPS 视角、AI/Anki 客户端与 UI（零 Three.js / 零 npm 依赖） |
| [assets/npcs-pixel.png](assets/npcs-pixel.png) | **7.67 KB** | 全部 **7 位 NPC × 4 帧动画**（共 28 张 `48×72` 像素立绘），`NEAREST` 锐利像素渲染 + 街灯受光 + 脚底阴影 |
| [server.py](server.py) | **~4.5 KB** | 纯 Python 3 标准库本地服务器 + `/api/chat` 无跨域 SSE 流式代理（无需 `pip install`） |

- **程序化日文招牌图集**：启动时由 Canvas 动态绘制 `1024×1024` 纹理，涵盖竖排发光招牌（`灯火ラーメン`、`純喫茶 琥珀`、`たこ焼き`）、蓝染 `麺` 暖帘、`24H あかりマート` 门头、`あったか〜い / つめた〜い` 自贩机、LED 车站 `発車標`、`雨夜駅` 站牌、木牌菜单 `品書き` 与湿润斑马线。
- **雨夜氛围与自选本地 BGM**：纯 GLSL 渲染雨滴涟漪倒影、10 盏动态街灯、电线杆与悬垂电线、斜落动画雨丝、摇曳赤提灯与飘落樱瓣；内置轻柔东京雨声与物品音效，支持右上角 **`🎵 本地BGM`** 一键导入你自己的 MP3 / WAV / FLAC 歌单（NPC 朗读日语时自动柔和降音）。

### 2. 全员 7 位 HD-2D 像素 AI NPC × 30 种可交互物品
7 位角色均拥有独立错峰呼吸与眨眼动画，并在右侧对话面板顶部同步展示动态像素立绘：

| 角色 | 场景位置 | 日语语域 | 特色物品与对话主题 |
| :--- | :--- | :--- | :--- |
| **🌸 花音（かのん）** | 朱红石桥畔 | 动漫女子高生口调 | 樱粉双马尾水手服看板娘；最爱收到蜜瓜汽水、昭和硬布丁、章鱼烧 |
| **☕ 蓮（れん）** | 純喫茶 琥珀 | 优雅丁寧語 | 银边圆眼镜咖啡师；虹吸咖啡、昭和硬布丁、黑胶唱片机、东京晚报 |
| **🐙 ハル** | 章鱼烧屋台 | 元气街头口调 | 红法被 + 白色钵卷头带；现烤章鱼烧、波子汽水、猫舌与夜市闲聊 |
| **🍜 源さん** | 灯火ラーメン | 温暖昭和大将口调 | 银发络腮胡 + 拧结头带；盐味拉面、面条硬度（`硬め`）、加面（`替え玉`）、煎饺 |
| **🏪 美咲（みさき）** | 24H あかりマート | 地道便利店敬语 | 薄荷白条纹制服；三文鱼饭团、炸鸡便当、微波炉加热、收银台结账、自贩机玉米浓汤 |
| **🚉 健太（けんた）** | 雨夜駅 改札 | 礼貌车站案内敬语 | 金徽大檐帽 + 白手套；售票机购票、Suica 闸机、换乘与雨天末班车（`終電`） |
| **⛩️ ユキ** | 桜の小社・古書路地 | 温柔文艺丁寧語 | 姬发长直发 + 梅红羽织袴裙；摇祈愿铃、绘马、黑猫克罗、旧文库本、樱花明信片 |

### 3. 极速流式对话 + 边聊边纠偏 + Anki 复习闭环
- **DeepSeek 极速流式响应**：默认开启 `thinking: disabled`（关闭推理等待）+ SSE 逐字流式吐字 + 静态前缀缓存结构，首字响应 ~1.2s；同时兼容 `deepseek-reasoner`、任意 OpenAI 兼容接口及本地 **Ollama**。
- **边聊边纠偏（轻量非打断）**：每条回复自带可一键显隐的 `<ruby>` 日语假名注音与语音朗读（支持 `🎤` `ja-JP` 语音输入），气泡下方固定带一行轻量提示：
  - `✨ 更自然的说法`：用一句地道口语润色你上一句的表达与助词；
  - `🎯 命中 Anki 词`：自然用出目标词即触发 3D 庆祝特效 + NPC 开心表情，并自动同步桌面端 AnkiConnect 复习评分。

### 4. 纯正 FPS 鼠标锁定视角（Pointer Lock）
- 点击 3D 画面即可隐藏指针进入 360° 第一人称自由漫步，无需拖拽；
- 准星瞄准任意物品左键或 `E` 直接拿起/触发（全程不退出 FPS），瞄准 NPC 自动呼出鼠标开聊，按 `Esc` 随时释放指针。

---

## 🚀 快速开始 (Quick Start)

仅需 **Python 3**（零外部依赖，无需 `pip install`）：

```bash
git clone https://github.com/STKoala/anki-yokocho.git
cd anki-yokocho

# 方式 A：通过环境变量自动启用 DeepSeek API（推荐）
export DEEPSEEK_API_KEY="sk-your-deepseek-key"
python3 server.py

# 方式 B：直接启动，稍后在网页左上角填入 API Key（不填 Key 也可体验内置离线对话）
python3 server.py
```

浏览器打开 **http://127.0.0.1:8787/** 即可进入东京・灯火横丁！

---

## 🔌 连接桌面版 Anki（AnkiConnect）

1. 在桌面版 Anki 安装 **AnkiConnect** 插件（插件码：`2055492159`）。
2. 打开 **工具 → 插件 → 选中 AnkiConnect → 配置**，确保 `webCorsOriginList` 包含本地地址后**重启 Anki**：
   ```json
   {
     "webBindAddress": "127.0.0.1",
     "webBindPort": 8765,
     "webCorsOriginList": ["http://127.0.0.1:8787", "http://localhost:8787", "*"]
   }
   ```
3. 保持桌面版 Anki 运行，在网页左上角点击 **「日语生活词库」 → 「连接并读取牌组」** 载入你的日语牌组（也支持直接导入本地 `.csv` / `.tsv` / `.json` 词表）。

---

## 🎮 操作指南 (Controls)

| 操作 | 说明 |
| :--- | :--- |
| **点击 3D 画面** | 进入 **FPS 360° 自由视角**（移动鼠标环顾四周） |
| `W / A / S / D` 或方向键 | 在雨夜商店街与石桥第一人称漫步 |
| 准星对准后 **左键 / `E`** | 拿起物品、互动道具或开启日语对话 |
| `Esc` | 释放鼠标指针（操作顶部按钮、小地图或结束对话） |
| 左下角小地图 | 点击一键滑翔直达任意街区 |
| 右上角 `🎵 本地BGM` / `🌧️ 雨声` | 导入本地音频歌单（左键暂停/继续，右键换歌）/ 开关东京雨声与音效 |
| 对话面板 `🎤` / `あ` | 日语语音输入 (`ja-JP`) / 一键显隐假名注音 |

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源，欢迎 Fork、扩建新的东京街区或提交 PR！
