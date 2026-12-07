<div align="center">

<img src="./assets/social-preview.png" alt="podcast-to-notion — Apple Silicon 本地优先 Podwise 平替 Agent Skill" width="100%" />

# Podcast to Notion Skill

**面向 Apple Silicon 的本地优先 Podwise 平替 Agent Skill —— 零外部转录 API、零 HuggingFace Token，56 分钟播客约 45 秒完成说话人分离 + 语音转录，并自动生成中英双语紫底笔记同步到 Notion。**

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald?style=flat-square)](./LICENSE)
[![Platform: Apple Silicon](https://img.shields.io/badge/Apple_Silicon-macOS_M1--M5-111827?style=flat-square&logo=apple&logoColor=white)](#环境要求)
[![Engine: MLX + CoreML](https://img.shields.io/badge/Local_AI-MLX_%2B_CoreML-7C3AED?style=flat-square)](#apple-silicon-本地性能实测)
[![Sync: Notion MCP](https://img.shields.io/badge/Notion-MCP_Sync-000000?style=flat-square&logo=notion&logoColor=white)](#notion-页面输出结构)
[![skills.sh](https://skills.sh/b/JinghaoZhao/podcast-to-notion-skill)](https://skills.sh/JinghaoZhao/podcast-to-notion-skill)
[![GitHub stars](https://img.shields.io/github/stars/JinghaoZhao/podcast-to-notion-skill?style=flat-square&logo=github&color=f59e0b)](https://github.com/JinghaoZhao/podcast-to-notion-skill/stargazers)

[English](./README.md) | **简体中文**

</div>

---

直接把 **小宇宙**、**Apple Podcasts**、**Spotify**、**RSS**、**YouTube** 链接或本地音频发给 **Antigravity**、**Claude Code** 或 **Codex**，即可在本地 Mac 完成全流程处理，并将完整 **Podwise 风格** 结构化笔记同步到你的 Notion 数据库：**Summary（内容摘要）**、**Takeaways（核心观点）**、**Q&A（问答提炼）**、**Keywords（术语表）**、**Highlights（带时间戳金句）**、**2 层折叠 Mindmap** 以及 **分章节完整逐字稿**（英文节目自动启用中英双语 `purple_bg` 紫底对照）。

## Notion 同步效果预览

<div align="center">
  <img src="./assets/notion-preview.png" alt="Synced Notion Output Preview — Full Podwise Bilingual Layout" width="100%" />
</div>

- **中文单语模式（`zh`）**：小宇宙等中文播客自动结合 Shownotes 纠错同音字与专有名词，完整保留中英混说词汇，输出清爽中文结构化笔记与分角色逐字稿。
- **中英双语模式（`en_bilingual`）**：英文播客自动在摘要、要点、问答、术语表、金句、脑图与每一段发言下方配对简体中文翻译，精准还原 Podwise 标志性的 Notion `purple_bg` 紫底排版。

---

## 为什么选择本地平替？与 Podwise / 云端方案对比

| 对比维度 | `podcast-to-notion`（本地 Skill） | Podwise（云端订阅） | 自写云端 API 脚本 |
|---|---|---|---|
| **使用成本** | **$0**（复用本地 Mac 与现有 AI Agent） | 按月订阅 / 按时长计费 | 语音 API + 说话人分离 + 大模型 API |
| **处理速度（56 分钟节目）** | **约 42–45 秒（~75× 实时）**（Apple M5 Pro） | 上传 + 云端排队 | 音频上传 + 异步轮询 |
| **隐私安全** | **100% 本地处理**，音频不上传任何第三方 | 音频需上传云端 | 音频需上传第三方 API |
| **Key 与 Token** | **零 ASR API Key，零 `HF_TOKEN`** | 需注册付费账号 | 需配置多个 Key 且申请受限 HF 权限 |
| **中英双语 `purple_bg`** | 全模块自动双语紫底对照 | 付费会员功能 | 需自行维护提示词与排版脚本 |
| **平台支持** | **小宇宙**、Apple Podcasts、Spotify、RSS、YouTube、本地音频 | 主流播客源 | 通常仅支持手动下载 MP3/RSS |
| **Agent + Notion 同步** | 原生 **Agent Skill** + **Notion MCP**（`≤9,000` 字符智能分块） | 内置 Notion 同步 | 手动粘贴或维护脆弱的 REST 脚本 |

---

## Apple Silicon 本地性能实测

<div align="center">
  <img src="./assets/benchmark.png" alt="Apple Silicon 本地实测基准 — 56 分钟音频约 45 秒完成" width="100%" />
</div>

- **说话人分离（Speaker Diarization）**：采用 [`Senko`](https://github.com/narcotic-sh/senko) CoreML Pyannote VAD + CAM++ 声纹模型 —— **完全不需要申请 `HF_TOKEN`**，稳健处理片头片尾 BGM 与多人对谈（55:57 音频耗时 **6.13 秒**，约 548× 实时；同时内置纯 MLX Sortformer v2.1 备选后端）。
- **本地语音识别（ASR）**：采用 `mlx-audio` 运行 [`mlx-community/Qwen3-ASR-1.7B-8bit`](https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit)，按说话轮次批处理推理，对中文普通话、英文以及句中中英混说表现极佳（234 段对话 / 20,940 字耗时 **35.91 秒**，约 93× 实时）。
- **生产级 Notion 渲染器**：纯 Python 标准库实现（耗时 **0.02 秒**），自动转义 Notion 中的 KaTeX `$` 与 XML `<` 字符、校验 XML 标签闭合，并按 `≤9,000` 字符边界确定性分块，确保 Notion MCP 写入零截断。

---

## 快速安装

### 1. 安装 Agent Skill

支持通用 `skills.sh` CLI 一键安装，或直接克隆到对应 Agent 的全局 Skills 目录：

```bash
# 推荐：通过 Vercel 开源 skills CLI 一键安装（需要 Node.js >= 22.20，支持 75+ Agent）
npx skills add JinghaoZhao/podcast-to-notion-skill -g

# 或直接指定目标 Agent：
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a antigravity
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a claude-code
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a codex
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a cursor
```

如果没有安装 Node.js，也可以直接用 `git clone` 克隆到对应 Agent 的全局 Skills 目录：

```bash
# Claude Code
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git ~/.claude/skills/podcast-to-notion

# Codex
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git ~/.agents/skills/podcast-to-notion

# Antigravity（或其他支持 Agent Skills 的客户端，替换为你的全局 skills 目录）
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git "$AGENT_SKILLS_DIR/podcast-to-notion"
```

*（如果同时使用多个 Agent，可只克隆一份到 `~/podcast-to-notion`，再软链接到各自的 `skills/` 目录。）*

### 2. 初始化本地 Python 3.12 MLX 环境（无需 sudo）

先通过 Homebrew 安装 [`uv`](https://docs.astral.sh/uv/getting-started/installation/)（其他安装方式见官方安装文档），再在已安装的 Skill 目录（`SKILL_DIR`）中初始化环境：

```bash
cd "<SKILL_DIR>"
command -v uv >/dev/null || brew install uv
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -e .

# 可选：启用 YouTube 链接解析
uv pip install --python .venv/bin/python ".[youtube]"
```

*（首次运行会自动下载开源的 `Qwen3-ASR-1.7B-8bit` MLX 权重约 2 GB 与 Senko CoreML 权重，**无需 HuggingFace Token**。）*

### 3. 配置 Notion MCP 与目标数据库

1. 在你的 AI 客户端中连接官方 **Notion MCP** 插件/服务。
2. 复制示例配置文件并填入你的播客 Notion 数据库 ID（也可以在首次对话时直接让 Agent 自动搜索并初始化你的 Notion 数据库）：

```bash
cp config/notion.example.json config/notion.json
```

`config/notion.json` 已加入 `.gitignore`，你的数据库 ID 仅保存在本地，不会被提交到 Git。

### 4. 直接丢链接使用

直接把小宇宙分享文案或任意播客链接发给你的 Agent：

> “用 `podcast-to-notion` 处理这期播客并同步到我的 Notion 数据库：`https://www.xiaoyuzhoufm.com/episode/...`”

---

## 整体流水线架构

```text
播客链接 / 小宇宙分享文案 / 本地音频
  │
  ├─ Stage 1: 多平台元数据与音频抓取 (Python 标准库)
  │    └─ episodes/<id>/{metadata.json, shownotes.md, audio.<ext>}
  │
  ├─ Stage 2: 本地说话人分离 + 语音识别 (Apple Silicon CoreML + MLX)
  │    ├─ macOS afconvert (或 ffmpeg)  ──▶ 16 kHz 单声道 WAV
  │    ├─ Senko CoreML VAD + CAM++    ──▶ diarization.json
  │    └─ mlx-audio Qwen3-ASR-1.7B    ──▶ transcript_raw.{json,md}
  │
  ├─ Stage 3: 校对、说话人对齐、中英翻译与结构化总结 (你的 AI Agent)
  │    └─ 按 prompts/podwise_synthesis.md 生成 notes.json
  │
  ├─ Stage 4: Notion 专属 Markdown 渲染与智能分块 (Python 标准库)
  │    └─ render_notion_md.py ──▶ final_podwise.md + notion_payload.json + notion_chunks/*
  │
  └─ Stage 5: 写入 Notion 数据库 (Notion MCP)
       └─ notion-create-pages + 顺序调用 notion-update-page(insert_content)
```

---

## 支持的播客平台

| 平台 | 解析方式 | 特性说明 |
|---|---|---|
| **小宇宙（Xiaoyuzhou）** | 原生页面/JSON 解析 | 支持直接粘贴小宇宙分享文案、自动剥离 `?s=` 追踪参数、自动提取 Shownotes 嘉宾与时间戳章节 |
| **Apple Podcasts** | iTunes Lookup API + RSS 回退 | 自动定位单集音频与高清封面 |
| **RSS / Atom 订阅源** | 标准库 XML 解析 | 支持 Podcasting 2.0 `podcast:person` 等元数据 |
| **Spotify** | 公开 oEmbed → RSS 反查 | 支持所有非独占公开播客节目 |
| **YouTube** | 可选 `yt-dlp` 扩展 | 提取音频并在 Notion 顶部自动生成 `<embed>` 视频播放器 |
| **本地音频文件** | 直接读取 | 支持 `.mp3`、`.m4a`、`.wav`、`.flac`、`.ogg`、`.opus`、`.mp4` |

---

## 独立 CLI 命令行用法

除了作为 Agent Skill 使用，也可以直接通过终端运行本地解析、转录与渲染脚本：

```bash
# 1. 抓取单集元数据、Shownotes 与音频
.venv/bin/python -m podcast_pipeline.ingest "<播客链接或本地音频路径>"

# 2. 运行本地说话人分离 + MLX Qwen3-ASR 转录
.venv/bin/python -m podcast_pipeline.transcribe "episodes/<episode_id>"

# 可选：切换为纯 MLX Sortformer v2.1 说话人分离后端（适合 ≤4 人对话）
.venv/bin/python -m podcast_pipeline.transcribe "episodes/<episode_id>" --backend sortformer

# 3. 生成 episodes/<episode_id>/notes.json 后，渲染 Notion Markdown 与上传分块
.venv/bin/python -m podcast_pipeline.render_notion_md \
  --metadata "episodes/<episode_id>/metadata.json" \
  --notes "episodes/<episode_id>/notes.json" \
  --out-dir "episodes/<episode_id>"
```

---

## Notion 页面输出结构

完整规范见 [`docs/podwise-notion-spec.md`](./docs/podwise-notion-spec.md)：

| 模块 | 中文单语模式（`zh`） | 中英双语模式（`en_bilingual`） |
|---|---|---|
| 顶部播放器 | `<audio>` 音频或 YouTube `<embed>` + 目录 TOC | 同左 |
| `## Summary` | 1–3 段浓缩总览 | 英文段落 + `<p color="purple_bg">` 中文翻译 |
| `## Takeaways` | 高信息量要点列表 | 英文 `<li>` + `<li color="purple_bg">` 中文要点成对展示 |
| `## Q&A` | `Q:` + `> A:` 问答对 | 英文问答 + 紫底中文问答成对展示 |
| `## Keywords` | `<table header-column="true">` 概念术语表 | 英文行与 `purple_bg` 中文行交替呈现 |
| `## Highlights` | `<callout icon="💡" color="gray_bg">` 带时间戳金句 | 同一 Callout 内含英文原文 + `purple_bg` 中文 |
| `## Mindmap` | 2 层折叠 `<toggle>` 思维导图（部分 → 章节 → 要点） | 英文导图 → `---` → `purple_bg` 中文导图 |
| `## Transcript` | `### 章节` + `📝` 小结 + `<b><u>发言人:</u></b>` | 双语章节标题、双语小结与双语逐段发言 |

---

## 自检与测试

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m podcast_pipeline.render_notion_md --self-test
```

---

## 环境要求

- **Apple Silicon Mac**（M1 / M2 / M3 / M4 / M5，建议 16 GB 及以上统一内存）
- **Python 3.11–3.13**（通过 `uv` 自动管理）
- **Notion MCP**（用于自动写入 Notion；若无需同步 Notion，本地 Markdown 与转录可完全离线运行）

---

## 姐妹项目

如果需要独立的本地交互式 Web 阅读器、Obsidian / SRT / VTT / HTML 多格式导出以及本地 Ollama 支持，欢迎查看姐妹项目 **[PodLocal](https://github.com/JinghaoZhao/podlocal)**（[在线 Demo](https://jinghaozhao.github.io/podlocal/)）。

---

## 开源协议

[MIT](./LICENSE) —— 如果这个项目帮你省下了播客转录订阅费，欢迎点个 ⭐ Star 支持！
