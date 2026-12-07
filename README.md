<div align="center">

<img src="./assets/social-preview.png" alt="podcast-to-notion — Local-First Podwise Alternative on Apple Silicon" width="100%" />

# Podcast to Notion Skill

**Local-first Apple Silicon Podwise alternative as an AI Agent Skill — turn any podcast into speaker-diarized, EN↔ZH bilingual Notion notes in ~45 seconds with zero transcription API keys.**

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald?style=flat-square)](./LICENSE)
[![Platform: Apple Silicon](https://img.shields.io/badge/Apple_Silicon-macOS_M1--M5-111827?style=flat-square&logo=apple&logoColor=white)](#requirements)
[![Engine: MLX + CoreML](https://img.shields.io/badge/Local_AI-MLX_%2B_CoreML-7C3AED?style=flat-square)](#local-apple-silicon-performance)
[![Sync: Notion MCP](https://img.shields.io/badge/Notion-MCP_Sync-000000?style=flat-square&logo=notion&logoColor=white)](#notion-output-structure)
[![skills.sh](https://skills.sh/b/JinghaoZhao/podcast-to-notion-skill)](https://skills.sh/JinghaoZhao/podcast-to-notion-skill)
[![GitHub stars](https://img.shields.io/github/stars/JinghaoZhao/podcast-to-notion-skill?style=flat-square&logo=github&color=f59e0b)](https://github.com/JinghaoZhao/podcast-to-notion-skill/stargazers)

**English** | [简体中文](./README_CN.md)

</div>

---

Drop a **Xiaoyuzhou (小宇宙)**, **Apple Podcasts**, **Spotify**, **RSS**, **YouTube**, or local audio link into **Antigravity**, **Claude Code**, or **Codex** — and get a complete **Podwise-style** page synced straight into your Notion database: **Summary**, **Takeaways**, **Q&A**, **Keywords Table**, **Timestamped Highlights**, **2-Level Mindmap**, and **Chaptered Full Transcript** with automatic **EN→ZH `purple_bg` bilingual translation**.

## What Gets Synced to Notion

<div align="center">
  <img src="./assets/notion-preview.png" alt="Synced Notion Output Preview — Full Podwise Bilingual Layout" width="100%" />
</div>

- **Single-language (`zh`)** for Mandarin episodes (proofread Simplified Chinese with code-switching preserved).
- **Bilingual (`en_bilingual`)** for English episodes — paired Simplified Chinese translations rendered in Podwise's signature Notion `purple_bg` style across every section, table row, callout, toggle, and speaker turn.

---

## Why Local? Comparison vs. Podwise & Cloud Workflows

| Capability | `podcast-to-notion` (Local Skill) | Podwise (SaaS) | DIY Cloud API Scripts |
|---|---|---|---|
| **Cost** | **$0** (uses your Mac + existing AI agent) | Monthly subscription / per-episode quota | Paid ASR + diarization + LLM API bills |
| **Speed (56-min show)** | **~42–45s (~75× RT)** on Apple M5 Pro | Upload + cloud queue latency | Network upload + API polling |
| **Audio Privacy** | **100% local** — audio never leaves your Mac | Uploaded to cloud servers | Uploaded to 3rd-party APIs |
| **API Keys & Tokens** | **Zero** ASR keys, **zero** `HF_TOKEN` | Account + subscription | OpenAI/Deepgram key + gated `HF_TOKEN` |
| **EN → ZH Bilingual** | Built-in Podwise `purple_bg` across all sections | Paid tier feature | Custom prompt & formatting code |
| **Supported Sources** | 小宇宙, Apple Podcasts, Spotify, RSS, YouTube, local audio | Major podcast feeds | Usually manual MP3 / RSS only |
| **Agent + Notion Sync** | Native **Agent Skill** + **Notion MCP** (`≤9,000`-char chunking) | Built-in Notion sync | Fragile REST scripts / manual paste |

---

## Local Apple Silicon Performance

<div align="center">
  <img src="./assets/benchmark.png" alt="Local Apple Silicon Benchmark — 56 minutes of audio in ~45 seconds" width="100%" />
</div>

- **Speaker Diarization**: [`Senko`](https://github.com/narcotic-sh/senko) CoreML Pyannote VAD + CAM++ embeddings — **zero `HF_TOKEN`**, handles intro/outro music and multi-speaker interviews cleanly (`6.13s` for 55:57 audio, ~548× RT; pure-MLX Sortformer v2.1 fallback included).
- **Speech Recognition (ASR)**: [`mlx-community/Qwen3-ASR-1.7B-8bit`](https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit) via `mlx-audio` — turn-aware batched inference that excels at Mandarin, English, and mid-sentence ZH–EN code-switching (`35.91s` for 234 turns / 20,940 chars, ~93× RT).
- **Production-Hardened Notion Renderer**: Stdlib-only Python renderer (`0.02s`) with automatic KaTeX `$` and XML `<` escaping, balanced Notion XML tag hygiene, and deterministic `≤9,000`-char chunking for zero-truncation Notion MCP uploads.

---

## Quick Install

### 1. Install the Agent Skill

Choose your preferred agent or install via the open `skills` CLI:

```bash
# Recommended: One-command install via Vercel's open skills CLI (Node.js >= 22.20, supports 75+ agents)
npx skills add JinghaoZhao/podcast-to-notion-skill -g

# Or target a specific agent directly:
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a antigravity
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a claude-code
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a codex
npx skills add JinghaoZhao/podcast-to-notion-skill -g -a cursor
```

Or clone directly without Node.js into your agent's global skills directory:

```bash
# Claude Code
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git ~/.claude/skills/podcast-to-notion

# Codex
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git ~/.agents/skills/podcast-to-notion

# Antigravity (or any other Agent Skills client — point to your agent's global skills folder)
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git "$AGENT_SKILLS_DIR/podcast-to-notion"
```

*(Prefer a single copy across multiple agents? Clone once to `~/podcast-to-notion` and symlink into each agent's `skills/` folder.)*

### 2. Bootstrap the Local Python 3.12 MLX Environment

Install [`uv`](https://docs.astral.sh/uv/getting-started/installation/) (e.g., via Homebrew on macOS) and create the local virtual environment inside your installed skill directory (`SKILL_DIR`):

```bash
cd "<SKILL_DIR>"
command -v uv >/dev/null || brew install uv
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -e .

# Optional: enable YouTube URL ingestion
uv pip install --python .venv/bin/python ".[youtube]"
```

*(First run downloads the open `Qwen3-ASR-1.7B-8bit` MLX weights (~2 GB) and Senko CoreML/CAM++ weights automatically — **no HuggingFace token required**.)*

### 3. Connect Notion MCP & Target Database

1. Enable the official **Notion MCP** plugin/server in your AI agent.
2. Copy the sanitized config template and add your podcast database IDs (or simply ask your agent to discover your Notion podcast database on the first run):

```bash
cp config/notion.example.json config/notion.json
```

`config/notion.json` is gitignored so your Notion database IDs stay strictly local.

### 4. Drop Any Podcast Link

> *"Process this podcast with `podcast-to-notion` and sync it to my Notion database: `https://www.xiaoyuzhoufm.com/episode/...`"*

---

## Architecture

```text
Podcast URL / Audio File
  │
  ├─ Stage 1: Ingest (stdlib Python)
  │    └─ episodes/<id>/{metadata.json, shownotes.md, audio.<ext>}
  │
  ├─ Stage 2: Local Diarization + ASR (Apple Silicon CoreML + MLX)
  │    ├─ macOS afconvert (or ffmpeg) ──▶ 16 kHz mono WAV
  │    ├─ Senko CoreML VAD + CAM++    ──▶ diarization.json
  │    └─ mlx-audio Qwen3-ASR-1.7B    ──▶ transcript_raw.{json,md}
  │
  ├─ Stage 3: Synthesis & EN-ZH Translation (Your AI Agent)
  │    └─ Follow prompts/podwise_synthesis.md ──▶ notes.json
  │
  ├─ Stage 4: Notion-Flavored Markdown Render (stdlib Python)
  │    └─ render_notion_md.py ──▶ final_podwise.md + notion_payload.json + notion_chunks/*
  │
  └─ Stage 5: Notion Sync (Notion MCP)
       └─ notion-create-pages + sequential notion-update-page(insert_content)
```

---

## Supported Platforms

| Platform | Ingestion Method | Notes |
|---|---|---|
| **Xiaoyuzhou (小宇宙)** | Native HTML/JSON parser | Extracts URL from raw Chinese share copy, strips `?s=` params, parses shownotes speakers & chapters |
| **Apple Podcasts** | iTunes Lookup API + RSS fallback | Automatic episode resolution & cover art |
| **Direct RSS / Atom** | Stdlib XML parser | Supports Podcasting 2.0 `podcast:person` & chapter metadata |
| **Spotify** | Public oEmbed → RSS lookup | Works for public non-exclusive shows |
| **YouTube** | Optional `yt-dlp` extra | Extracts audio + embeds `<embed>` video player in Notion |
| **Local Audio Files** | Direct file ingestion | `.mp3`, `.m4a`, `.wav`, `.flac`, `.ogg`, `.opus`, `.mp4` |

---

## Standalone CLI Reference

You can also run the local ingestion, diarization/ASR, and Notion Markdown rendering stages directly from the terminal:

```bash
# 1. Ingest episode metadata, shownotes, and audio
.venv/bin/python -m podcast_pipeline.ingest "<PODCAST_URL_OR_AUDIO_PATH>"

# 2. Run local speaker diarization + MLX Qwen3-ASR transcription
.venv/bin/python -m podcast_pipeline.transcribe "episodes/<episode_id>"

# Optional: use pure-MLX Sortformer v2.1 diarizer (<= 4 speakers)
.venv/bin/python -m podcast_pipeline.transcribe "episodes/<episode_id>" --backend sortformer

# 3. After generating episodes/<episode_id>/notes.json, render Notion Markdown + chunks
.venv/bin/python -m podcast_pipeline.render_notion_md \
  --metadata "episodes/<episode_id>/metadata.json" \
  --notes "episodes/<episode_id>/notes.json" \
  --out-dir "episodes/<episode_id>"
```

---

## Notion Output Structure

Every synced page mirrors Podwise's structured Notion layout (see [`docs/podwise-notion-spec.md`](./docs/podwise-notion-spec.md)):

| Section | Single-Language (`zh`) | Bilingual (`en_bilingual`) |
|---|---|---|
| Top Embed | `<audio>` / YouTube `<embed>` + TOC | Same |
| `## Summary` | 1–3 paragraph overview | English + `<p color="purple_bg">` Chinese |
| `## Takeaways` | Bulleted insights | Paired `<li>` + `<li color="purple_bg">` |
| `## Q&A` | `Q:` + `> A:` pairs | Paired EN + `purple_bg` ZH |
| `## Keywords` | `<table header-column="true">` glossary | Alternating EN + `purple_bg` ZH rows |
| `## Highlights` | `<callout icon="💡" color="gray_bg">` quotes | Original + `purple_bg` ZH inside callout |
| `## Mindmap` | 2-level `<toggle>` tree (Parts → Chapters → Bullets) | EN tree → `---` → `purple_bg` ZH tree |
| `## Transcript` | `### Chapter` + `📝` callout + `<b><u>Speaker:</u></b>` | Bilingual headings, callouts, and turns |

---

## Repository Structure

```text
.
├── SKILL.md                           # Main Agent Skill instructions & runbook
├── README.md                          # English documentation
├── README_CN.md                       # 简体中文文档
├── LICENSE                            # MIT License
├── pyproject.toml                     # uv / Hatchling package config
├── assets/                            # Visual previews & benchmark graphics
├── config/
│   └── notion.example.json            # Sanitized Notion database config template
├── prompts/
│   └── podwise_synthesis.md           # Agent synthesis, proofreading & EN-ZH translation spec
├── docs/
│   └── podwise-notion-spec.md         # Exact Notion-flavored Markdown & chunking spec
├── src/podcast_pipeline/
│   ├── schema.py                      # Canonical dataclasses for metadata, turns & notes
│   ├── ingest.py                      # Multi-platform episode & audio ingestor
│   ├── audio.py                       # macOS afconvert / ffmpeg 16 kHz mono WAV prep
│   ├── diarize.py                     # Senko CoreML + CAM++ (and Sortformer) diarization
│   ├── transcribe.py                  # Turn-aware batched MLX Qwen3-ASR engine
│   └── render_notion_md.py            # Stdlib Notion-flavored Markdown renderer & chunker
└── tests/
    └── test_ingest.py                 # Offline unit tests
```

---

## Testing

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m podcast_pipeline.render_notion_md --self-test
```

---

## Requirements

- **macOS on Apple Silicon** (M1 / M2 / M3 / M4 / M5; 16 GB+ unified memory recommended)
- **Python 3.11–3.13** (managed automatically via `uv`)
- **Notion MCP** connected in your AI agent for automatic Notion publishing *(local Markdown output works completely offline without Notion)*

---

## Sister Project

Looking for a standalone interactive Web UI, Obsidian/SRT/VTT/HTML export, and local Ollama support? Check out our sister project **[PodLocal](https://github.com/JinghaoZhao/podlocal)** ([Live Demo](https://jinghaozhao.github.io/podlocal/)).

---

## License

[MIT](./LICENSE) — if this saved you a podcast transcription subscription, consider giving the repo a ⭐!
