# 東京・灯火横丁 (Anki Yokocho)

> **一个零外部框架、总核心仅 ~72 KB (gzip) 的纯 WebGL2 3D 东京雨夜日语生活沙盒 × DeepSeek 流式 AI NPC × 16 乐器非均匀调式编曲引擎 × AnkiConnect 实时联动。**
>
> *A zero-framework WebGL2 3D rainy Tokyo backstreet for immersive Japanese learning — featuring 7 DeepSeek-powered AI NPCs (including an HD-2D pixel-art heroine), 30 interactive everyday items, a 4-track 16-instrument procedural modal City Pop / Jazz synth engine with asymmetrical harmonic rhythms & dynamic bursts, inline phrasing coaching, and real-time AnkiConnect SRS sync.*

![東京・灯火横丁 Preview](docs/preview.png)
![二次元看板娘 花音](docs/preview-kanon.png)

## ✨ 核心特性 (Highlights)

- **极致轻量的纯程序化 3D 世界（零 3D 模型 / 零外部音频 / 零第三方 JS 库）**
  - 全部前端逻辑、着色器与合成器集成在单个 [index.html](index.html)（gzip 仅 **~70 KB**）+ 1 张 `1.82 KB` 4 帧手绘像素图 [assets/kanon-pixel.png](assets/kanon-pixel.png)，未引入 Three.js 或任何外部框架。
  - 运行时通过 HTML5 Canvas 动态绘制 `1024×1024` 高清日文招牌图集：竖排发光招牌（`灯火ラーメン`、`純喫茶 琥珀`、`たこ焼き`）、蓝染 `麺` 暖帘、`24H あかりマート` 便利店门头、`あったか〜い / つめた〜い` 自贩机、LED 车站 `発車標`、`雨夜駅` 站牌、木牌菜单 `品書き` 与湿润斑马线。
  - 纯 GLSL ES 3.00 渲染雨滴涟漪倒影、多光源街灯、电线杆与弧形悬垂电线、斜落动画雨丝、摇曳赤提灯与飘落樱瓣；纯 Web Audio API 实时编曲合成 **4 条 × 48 小节（单轮约 2 分钟 · 6 幕递进能量弧线）× 16 乐器** 配乐引擎（`🎷 Modal City Pop` / `☕ 喫茶Jazz` / `🌸 桜Lo-Fi` / `🌊 海风Fusion`）：每段核心非均匀动机先沉稳铺陈 8–16 小节，再经 `I.雨夜浮雾 (30%) → II.律动成形 (56%) → III.松弛绽放 (76%) → IV.璀璨爆发 (98%) → V.夕阳余韵 (52%) → VI.深夜留白 (34%)` 分层解锁乐器与高潮爆发（开放爵士排列立体声 Fender Rhodes、Slap/指弹电贝斯、拉丁康加/沙锤/响指/爵士叮叮镲、Clean Funk 吉他、宽声场暖弦乐、铜管齐奏、尼龙竖琴滑音瀑布、马林巴/卡林巴、颤音琴、爵士长笛、高音萨克斯、弱音号、Moog 模拟滑音合成器、钢片琴星光与反向滤波推起），左下角同步显示实时和弦、乐章与能量进度条。
- **把背卡片变成真实的东京生活体验（30 种可交互物品 + 7 位不同语域 AI NPC）**
  - **🌸 花音（かのん · 桜坂高校看板娘 · HD-2D 像素精灵 + 动漫口语）**：仅 **1.82 KB** 的 4 帧纯手绘像素精灵图（`NEAREST` 锐利像素 + 3D 街灯受光与脚底阴影，像《八方旅人》一样立在 3D 雨夜街景中），自带呼吸、微风摆尾、定时眨眼；对话窗口复用同一张图同步切换 `^ ^` 开心笑眼 + 爱心星光！送她蜜瓜汽水、昭和硬布丁或章鱼烧会触发专属反应。
  - **🏪 美咲**（24H 便利店店员 · 敬语）：从开放冷柜拿起三文鱼饭团或炸鸡便当 → 放进微波炉加热 → 拿去收银台结账；门口自贩机投币可得热玉米浓汤。
  - **🍜 源さん**（灯火拉面屋大将 · 温暖口语）：点盐味拉面、选面条硬度（`硬め`）、加面（`替え玉`）、点煎饺。
  - **☕ 蓮**（昭和純喫茶 琥珀 · 丁寧語）：虹吸咖啡、昭和硬布丁、蜜瓜汽水、可开关黑胶唱片机与东京晚报。
  - **🐙 ハル**（章鱼烧屋台 · 元气口语）：现烤章鱼烧、波子汽水、昭和红圆邮筒与街角自行车。
  - **🚉 健太**（雨夜駅站务员 · 礼貌案内）：电车售票机买票、刷 Suica 闸机、问换乘与末班车（`終電`）。
  - **⛩️ ユキ**（樱花小社・古书路地 · 温柔丁寧語）：摇神社祈愿铃、看绘马、撸巷口黑猫 Kuro、聊旧文库本与寄樱花明信片。
- **边聊边纠偏 + Anki 自动复习闭环**
  - NPC 会实时感知你手里拿着的物品并入戏接话，回复自带可显隐 `<ruby>` 日语假名注音与语音朗读（支持 `🎤` 日语语音输入）。
  - 每条 NPC 回复下方固定附带一行轻量微条：**`✨ 更自然的说法`**（润色你上一句的日语口吻与助词）+ **`🎯 命中 Anki 词`**（只要你在对话中自然用出目标词，自动触发 3D 庆祝特效并向桌面版 AnkiConnect 同步 `Good` 评分）。
- **纯正 FPS 鼠标锁定视角（Pointer Lock）**
  - 点击 3D 画面即隐藏指针进入 360° 第一人称自由视角，鼠标直接平滑转动视角（无边界、无需拖拽）；中心准星瞄准任意物品左键或按 `E` 拿起/互动（全程不退出 FPS），瞄准 NPC 左键/`E` 自动呼出鼠标开聊，按 `Esc` 随时释放鼠标操作界面。

---

## 🚀 快速开始 (Quick Start)

仅需 Python 3（标准库，无需 `pip install`）：

```bash
git clone https://github.com/STKoala/anki-yokocho.git
cd anki-yokocho

# 方式 A：通过环境变量自动启用 DeepSeek API（推荐）
export DEEPSEEK_API_KEY="sk-your-deepseek-key"
python3 server.py

# 方式 B：直接启动，稍后在网页左上角点击按钮填入 Key（不填 Key 也可使用内置离线引擎）
python3 server.py
```

在浏览器打开 **http://127.0.0.1:8787/** 即可进入灯火横丁！

> `server.py` 仅 122 行纯 Python 标准库代码，提供本地静态服务与 `/api/chat` 无跨域代理，也兼容 `deepseek-reasoner` 及本地 **Ollama**（`http://127.0.0.1:11434/v1/chat/completions`）。

---

## 🔌 连接桌面版 Anki（AnkiConnect）

1. 在桌面版 Anki 安装 **AnkiConnect** 插件（插件码：`2055492159`）。
2. 打开 **工具 → 插件 → 选中 AnkiConnect → 配置**，确保 `webCorsOriginList` 包含本地地址并**重启 Anki**：
   ```json
   {
     "webBindAddress": "127.0.0.1",
     "webBindPort": 8765,
     "webCorsOriginList": ["http://127.0.0.1:8787", "http://localhost:8787", "*"]
   }
   ```
3. 保持桌面版 Anki 运行，在网页左上角点击 **「日语生活词库」 → 「连接并读取牌组」**，选择你的日语牌组载入即可。

---

## 🎮 操作指南 (Controls)

| 操作 | 说明 |
| :--- | :--- |
| **点击 3D 画面** | 进入纯正 **FPS 360° 视角**（隐藏指针，直接移动鼠标转动视角） |
| `W / A / S / D` 或方向键 | 在商店街与石桥第一人称漫步 |
| 准星对准后 **左键 / `E`** | 拿起物品、触发动作或自动释放鼠标开启日语对话 |
| `Esc` | 随时释放鼠标指针（操作顶部按钮、小地图或结束对话） |
| 点击左下角小地图 | 一键滑翔直达任意街区角落 |
| 对话面板 `🎤` / `あ` | 日语语音输入 (`ja-JP`) / 一键显隐假名注音 |

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源，欢迎 Fork、二次创作新街区或提交 PR！
