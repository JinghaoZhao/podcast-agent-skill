<div align="center">

<img src="./assets/social-preview.png" alt="Podcast Agent Skill — Universal Local-First AI Agent Skill for Podcasts" width="100%" />

# Podcast Agent Skill

**Universal local-first AI Agent Skill for Claude Code, Antigravity, Codex, Cursor & OpenClaw — turn any podcast from 15+ platforms into structured notes, 9-language bilingual transcripts, cross-episode Q&A, and 11 exports (Obsidian, Notion, Readwise, Logseq, Tana, Anki, Markdown, SRT/VTT, HTML).**

[![CI](https://github.com/JinghaoZhao/podcast-agent-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/JinghaoZhao/podcast-agent-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald?style=flat-square)](./LICENSE)
[![Works with: Claude Code · Antigravity · Codex · Cursor](https://img.shields.io/badge/Agent_Skill-Claude_Code_%C2%B7_Antigravity_%C2%B7_Codex_%C2%B7_Cursor-7C3AED?style=flat-square)](#1-click-install-for-ai-agents)
[![Local ASR: MLX + faster-whisper](https://img.shields.io/badge/Local_ASR-75x_RT_MLX_%2B_faster--whisper-0EA5E9?style=flat-square)](#local-acoustic-performance)
[![Featured in: agentic-awesome-skills (51k★)](https://img.shields.io/badge/Featured_in-agentic--awesome--skills_(51k★)-10B981?style=flat-square&logo=github)](https://github.com/sickn33/agentic-awesome-skills/blob/main/skills/podcast-local-notes/SKILL.md)
[![GitHub stars](https://img.shields.io/github/stars/JinghaoZhao/podcast-agent-skill?style=flat-square&logo=github&color=f59e0b)](https://github.com/JinghaoZhao/podcast-agent-skill/stargazers)

**English** | [简体中文](./README_CN.md) | [日本語](./README_JA.md) | [한국어](./README_KO.md)

</div>

> **Renamed from `podcast-to-notion-skill` → `podcast-agent-skill` (`v0.2.0`)!** All previous GitHub links redirect automatically. Notion MCP sync remains 100% first-class — now expanded to **15+ podcast platforms**, **11 PKM/study exports**, **9 languages**, **13 open & developer-friendly AI providers**, and **cross-platform macOS + Linux + Windows** local transcription!
>
> **Want a visual Web Reader, double-click macOS App, Docker Compose self-hosting, or native SwiftUI iOS App?** Check out our sibling flagship app **[PodLocal](https://github.com/JinghaoZhao/podlocal)** ([🚀 Live Zero-Install Sample Note →](https://podlocal.madvincent.app/demo/) · `brew install --cask jinghaozhao/tap/podlocal`).

---

## 1-Click Install for AI Agents

Install directly into **Claude Code, Antigravity, Codex, Cursor, or OpenClaw** via [`skills.sh`](https://skills.sh):

```bash
# Install globally across supported AI coding agents
npx skills add JinghaoZhao/podcast-agent-skill -g

# Or target a specific agent (e.g. Claude Code / Cursor / Codex)
npx skills add JinghaoZhao/podcast-agent-skill -g -a claude-code
```

Then simply paste any podcast link or ask your agent:
- *"Turn this Overcast / Apple Podcasts / Spotify / Xiaoyuzhou / YouTube episode into Obsidian & Anki notes."*
- *"Transcribe this English podcast locally and sync bilingual Japanese/Chinese Podwise-style notes to Notion."*
- *"Search Apple Podcasts for Acquired, process the latest episode, and export to Readwise + Logseq."*
- *"Ask my podcast library what guests said about local inference vs cloud APIs."*

---

## What's New in `v0.2.0` — Universal Multi-Platform Podcast Skill

- **15+ Podcast Inputs + Built-in Discovery**:
  - **Built-in iTunes Search & RSS Preview**: `podcast-agent search "Lex Fridman"` + RSS / OPML auto-watch (`podcast-agent watch`).
  - **Universal 4-Layer Episode Resolver**: **Apple Podcasts**, **Spotify** (oEmbed → RSS), **Overcast**, **Pocket Casts**, **Castro**, **Substack Podcasts**, **Podbean**, **Castbox**, **Transistor**, **Buzzsprout**, **Snipd**, **YouTube** (`yt-dlp`), **Xiaoyuzhou (小宇宙)** (raw share text + shownotes chapters), **RSS / Atom**, **OPML**, any webpage with JSON-LD `PodcastEpisode` / `<audio>` / `og:audio`, and local audio files.
- **11 Output Targets (No Longer Locked to Notion!)**:
  - **Obsidian Vault** (YAML frontmatter, callouts, `[[wiki-links]]`, nested Mindmap)
  - **Notion (MCP + REST API)** (Podwise layout: `purple_bg` bilingual blocks, `<audio>`, `<toggle>`, `<callout>`, KaTeX `$` & XML `<` escaping, `≤9,000`-char chunks)
  - **Readwise** (direct API via `READWISE_TOKEN` + official Highlights CSV)
  - **Logseq** (`property:: value` outliner + collapsed transcript)
  - **Tana Paste** (`%%tana%%` `#podcast` supertag)
  - **Anki Flashcards** (`.tsv` generated from Glossary + Q&As + Bilingual Highlights)
  - **Clean Markdown** (Bear, Apple Notes, Craft, Capacities, Heptabase, Joplin)
  - **SRT / VTT** (speaker-prefixed & optional bilingual subtitles), **Standalone Offline HTML**, and **JSON**
- **Cross-Platform Local ASR (Zero ASR API Keys, Zero `HF_TOKEN`)**:
  - **Apple Silicon Macs (`--asr-backend mlx`)**: ~45s for a 56-minute episode (~75× RT) via **Senko** CoreML diarization + **Qwen3-ASR-1.7B-8bit** MLX.
  - **Linux / Windows / Intel Macs (`--asr-backend faster-whisper`)**: automatic cross-platform fallback (`int8` CPU / `float16` CUDA).
- **Zero-Extra-Key Host Agent Synthesis OR 13 Built-In AI Platforms (Anthropic/Claude Removed)**:
  - Let **Antigravity / Codex / Cursor / OpenClaw** synthesize notes directly with zero extra API keys — or automate batch CLI runs with **Ollama, LM Studio, vLLM, Google Gemini (Free Tier), Groq (Free Tier), OpenRouter, OpenAI, xAI Grok, DeepSeek, Together AI, Mistral AI, SiliconFlow**, or any custom OpenAI-compatible endpoint.
- **Universal 9-Language Bilingual Mode (`--target-lang`)**:
  - `none` (monolingual), `en`, `zh`, `ja`, `ko`, `es`, `fr`, `de`, `pt`.
- **Cross-Episode "Ask Your Library" RAG (`podcast-agent ask`)**:
  - Bilingual EN+CJK BM25 retrieval + optional LLM synthesis across your entire local podcast library with grounded `[MM:SS]` citations.

---

## Local Acoustic Performance

<div align="center">
  <img src="./assets/benchmark.png" alt="Apple Silicon Local Benchmark — 56-minute episode in ~45 seconds" width="100%" />
</div>

- **Apple Silicon Native (`mlx`)**: `/usr/bin/afconvert` (zero mandatory ffmpeg) + [`Senko`](https://github.com/narcotic-sh/senko) CoreML Pyannote VAD & CAM++ (`6.13s` for 55:57, zero `HF_TOKEN`; pure-MLX Sortformer fallback) + [`mlx-community/Qwen3-ASR-1.7B-8bit`](https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit) (`35.91s`, strong multilingual & code-switching accuracy).
- **Cross-Platform (`faster-whisper`)**: Lazy imports keep zero Apple-only packages on Linux/Windows.

---

## Output Preview (Notion & PKM)

<div align="center">
  <img src="./assets/notion-preview.png" alt="Podwise-style structured and bilingual podcast notes preview" width="100%" />
</div>

---

## Standalone CLI Usage (Optional)

You can use this repository either as an **AI Agent Skill** or directly from the terminal:

```bash
# 1. Clone & install
git clone https://github.com/JinghaoZhao/podcast-agent-skill.git
cd podcast-agent-skill
uv venv --python 3.12 && uv pip install -e .
# On Linux/Windows/Intel Macs also install faster-whisper:
# uv pip install -e ".[whisper]"

# 2. Search podcasts on Apple iTunes
podcast-agent search "Acquired" --country us

# 3. Full pipeline: Ingest -> Local ASR -> Synthesize -> Export to multiple targets
podcast-agent run "https://overcast.fm/+..." \
  --llm auto \
  --target-lang none \
  --export obsidian,notion-md,readwise-csv,anki,srt

# 4. Ask across your entire local podcast library
podcast-agent ask "What did guests say about open-weight local models?"

# 5. Subscribe via OPML & auto-watch new episodes
podcast-agent feed import subscriptions.opml
podcast-agent watch --once --limit 1 --llm auto --export obsidian,logseq
```

---

## Two-Repo Ecosystem: Which One Should You Pick?

| | **`podcast-agent-skill` (This Repo)** | **[`PodLocal`](https://github.com/JinghaoZhao/podlocal)** |
|---|---|---|
| **Best For** | AI coding agent users (**Claude Code / Antigravity / Codex / Cursor**) who want a lightweight, zero-bloat skill + CLI | Anyone wanting a full **Visual Web Reader**, double-click **macOS `.app`**, **Docker Compose**, **Mobile PWA**, & native **SwiftUI iOS App** |
| **Inputs / Outputs / ASR** | Identical core engine: 15+ platforms, 11 exports, 9 languages, 13 open & developer-friendly AI providers, MLX + `faster-whisper` | Same core engine + interactive Web UI (`⌘J`/`⌘⇧J` clickable audio seek, visual `⚙️ Settings`, Discover tab, iOS Share Extension) |
| **Install** | `npx skills add JinghaoZhao/podcast-agent-skill -g` | [Live Sample Note](https://podlocal.madvincent.app/demo/) · `brew install --cask jinghaozhao/tap/podlocal` · `docker run` · `uvx` |

---

## License

MIT — see [LICENSE](./LICENSE).
