<div align="center">

<img src="./assets/social-preview.png" alt="Podcast Agent Skill — 全球多平台本地优先播客 AI Agent Skill" width="100%" />

# Podcast Agent Skill

**面向 Claude Code、Antigravity、Codex、Cursor 与 OpenClaw 的全球通用本地播客 AI Agent Skill —— 支持 15+ 播客平台输入、75× 实时本地语音转写、9 语种双语结构化笔记、跨集问答与 11 种主流知识库/闪卡导出（Obsidian、Notion、Readwise、Logseq、Tana、Anki、Markdown、SRT/VTT、HTML）。**

[![CI](https://github.com/JinghaoZhao/podcast-agent-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/JinghaoZhao/podcast-agent-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald?style=flat-square)](./LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-Claude_Code_%C2%B7_Antigravity_%C2%B7_Codex_%C2%B7_Cursor-7C3AED?style=flat-square)](#一键安装到-ai-agent)
[![GitHub stars](https://img.shields.io/github/stars/JinghaoZhao/podcast-agent-skill?style=flat-square&logo=github&color=f59e0b)](https://github.com/JinghaoZhao/podcast-agent-skill/stargazers)

[English](./README.md) | **简体中文** | [日本語](./README_JA.md) | [한국어](./README_KO.md)

</div>

> **由 `podcast-to-notion-skill` 正式升级更名为 `podcast-agent-skill`（`v0.2.0`）！** 所有旧 GitHub 链接永久自动 301 跳转。原生 Notion MCP 紫底双语同步依然 100% 保留，同时全面升级为 **15+ 全球播客输入 + 11 种知识库导出 + 9 语种双语 + 13 个内置 AI 平台（已移除 Anthropic/Claude）+ macOS/Linux/Win 跨平台本地转写**！
>
> **想要带可视化 Web 阅读器、双击启动 macOS App、Docker 自托管或原生 SwiftUI iOS App 的完整客户端？** 请看兄弟旗舰仓库 **[PodLocal](https://github.com/JinghaoZhao/podlocal)**（[选择你的设备](https://podlocal.madvincent.app/zh/#start)）。

---

## 一键安装到 AI Agent

通过 [`skills.sh`](https://skills.sh) 一行命令安装到 **Claude Code / Antigravity / Codex / Cursor / OpenClaw**：

```bash
# 全局安装到所有受支持的 AI Agent
npx skills add JinghaoZhao/podcast-agent-skill -g

# 或指定安装到 Claude Code
npx skills add JinghaoZhao/podcast-agent-skill -g -a claude-code
```

装完后直接给 Agent 丢链接说话即可：
- *「帮我把这期小宇宙 / Apple Podcasts / Overcast / Spotify / YouTube 播客本地转写，整理成 Obsidian 笔记和 Anki 闪卡」*
- *「把这期英文科技播客做中英双语 Podwise 风格笔记，直接通过 Notion MCP 写入我的播客知识库」*
- *「在 Apple Podcasts 里搜一下 Acquired，抓最新一期导出到 Readwise 和 Logseq」*
- *「问一下我本地所有播客笔记里，嘉宾对端侧本地推理的观点有哪些」*

---

## `v0.2.0` 核心能力一览

- **15+ 播客平台输入 + 内置搜索订阅**：
  - 内置 Apple iTunes 播客搜索（`podcast-agent search`）与 RSS / OPML 订阅巡检（`podcast-agent watch`）。
  - 4 层通用解析器原生支持：**小宇宙（直接粘贴 App 分享文案自动去参+解析 Shownotes 章节）**、**Apple Podcasts**、**Spotify**、**Overcast**、**Pocket Casts**、**Castro**、**Substack**、**Podbean**、**Castbox**、**Transistor**、**Buzzsprout**、**Snipd**、**YouTube（`yt-dlp`）**、**RSS/Atom**、任意带 `PodcastEpisode`/`<audio>` 的网页以及本地音视频文件。
- **11 种主流知识库与学习工具导出**：
  - **Obsidian**（YAML 元数据 + Callouts + `[[双链]]` + 思维导图）
  - **Notion（MCP + REST API）**（Podwise 风格 `purple_bg` 紫底双语块、`<audio>`、`<toggle>`、防 KaTeX `$` 与 `<` 转义、`≤9,000` 字符自动分片）
  - **Readwise（API + CSV）**、**Logseq**、**Tana Paste**、**Anki 闪卡（`.tsv`）**、**通用 Markdown（Bear / Apple Notes / Craft / Capacities）**、**SRT / VTT 双语字幕**、**单文件离线 HTML**、**JSON**。
- **跨平台本地转写（零语音 API 费用、零 `HF_TOKEN`）**：
  - **Apple Silicon Mac（`mlx`）**：Senko CoreML 说话人分离 + Qwen3-ASR-1.7B-8bit，56 分钟播客约 **45 秒**完成（~75× 实时），中英混说识别极稳。
  - **Linux / Windows / Intel Mac（`faster-whisper`）**：自动无痛回退 CPU `int8` / CUDA `float16`。
- **零额外 Key 复用宿主 Agent，或接入 13 个内置 AI 平台（已移除 Claude）**：
  - 在 Antigravity / Codex / Cursor / OpenClaw 里可直接复用当前 Agent 零额外费用生成笔记；也支持批量 CLI 调用 **Ollama / LM Studio / vLLM（免费离线）**、**Gemini / Groq / OpenRouter / 硅基流动（免费额度）**、**DeepSeek / OpenAI / Grok / Together / Mistral** 或任意自定义 OpenAI 兼容接口。
- **9 语种通用双语对照（`--target-lang`）**：支持 `none`、`zh`、`en`、`ja`、`ko`、`es`、`fr`、`de`、`pt`。
- **跨集知识库问答（`podcast-agent ask`）**：中英双语 BM25 + 可选 LLM 综合回答，附带 `[MM:SS]` 精准时间戳引用。

---

## 独立 CLI 用法（可选）

```bash
git clone https://github.com/JinghaoZhao/podcast-agent-skill.git
cd podcast-agent-skill
uv venv --python 3.12 && uv pip install -e .

# 搜播客
podcast-agent search "硅谷101"

# 一键全流程：下载 -> 本地转写 -> AI 总结 -> 多平台导出
podcast-agent run "https://www.xiaoyuzhoufm.com/episode/..." \
  --llm auto \
  --target-lang zh \
  --export obsidian,notion-md,anki,srt

# 跨集检索问答
podcast-agent ask "嘉宾怎么看本地部署大模型？"
```

---

## 许可证

MIT — 详见 [LICENSE](./LICENSE)。
