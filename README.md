# Podcast to Notion Skill (`podcast-to-notion`)

A local-first **Apple Silicon** Agent Skill & Python pipeline that replicates **Podwise** end-to-end — **zero external transcription API keys, zero HuggingFace tokens** — and publishes structured podcast notes + full speaker-diarized transcripts (with English–Chinese bilingual mode) directly into Notion via **Notion MCP**.

Works seamlessly with **Antigravity**, **Claude Code**, **Codex**, or as a standalone local CLI.

---

## Highlights

- **100% Local Audio Processing on Apple Silicon**:
  - **Speaker Diarization**: [`Senko`](https://github.com/narcotic-sh/senko) CoreML Pyannote VAD + CAM++ embeddings (zero `HF_TOKEN`, handles BGM intro/outro + multi-speaker interviews; pure-MLX Sortformer v2.1 fallback included).
  - **Speech Recognition (ASR)**: [`mlx-community/Qwen3-ASR-1.7B-8bit`](https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit) via `mlx-audio` — excels at Mandarin, English, and mid-sentence ZH-EN code-switching.
  - **Fast**: A **56-minute** episode diarizes and transcribes in **~45 seconds** on Apple Silicon M5 Pro (~75× real-time, `RTF = 0.013`).
- **Agent-Powered Synthesis & Bilingual Translation (Zero Extra LLM API)**:
  - Your coding/assistant agent proofreads ASR homophones using shownotes, resolves real host/guest names, and generates all Podwise sections: **Summary**, **Takeaways**, **Q&A**, **Keywords Table**, **Timestamped Highlights**, **2-Level Mindmap**, and **Chaptered Full Transcript**.
  - **Automatic EN→ZH Bilingual Mode**: English podcasts automatically receive paired Simplified Chinese translations rendered in Podwise's signature Notion `purple_bg` style across every section and transcript turn.
- **Multi-Platform Ingestion**:
  - **Xiaoyuzhou (小宇宙)** (extracts URLs from raw share text, strips `?s=` tracking params, parses shownotes speakers & chapters)
  - **Apple Podcasts** (iTunes Lookup API + RSS fallback)
  - **Direct RSS / Atom feeds** (including Podcasting 2.0 `podcast:person`)
  - **Spotify** (public oEmbed → RSS lookup for non-exclusive shows)
  - **YouTube** (optional `yt-dlp` extra) & **Local audio files** (`.mp3`, `.m4a`, `.wav`, `.flac`, `.ogg`, etc.)
- **Production-Hardened Notion MCP Renderer**:
  - Stdlib-only Notion-flavored Markdown renderer with automatic KaTeX `$` & XML `<` escaping, balanced XML tag hygiene, and deterministic `<= 9,000`-char chunking for reliable Notion MCP uploads.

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

## Quick Start

### 1. Install as an Agent Skill

Clone into your agent's global skills directory (or symlink from a local workspace):

```bash
# Antigravity
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git ~/.gemini/config/skills/podcast-to-notion

# Or clone anywhere and symlink
git clone https://github.com/JinghaoZhao/podcast-to-notion-skill.git ~/Podcast
ln -sfn ~/Podcast ~/.gemini/config/skills/podcast-to-notion
```

### 2. Bootstrap the Local Python 3.12 MLX Environment

```bash
cd ~/.gemini/config/skills/podcast-to-notion  # or your cloned directory
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -e .

# Optional: enable YouTube URL ingestion
uv pip install --python .venv/bin/python ".[youtube]"
```

*(First run downloads the open `Qwen3-ASR-1.7B-8bit` MLX weights (~2 GB) and Senko CoreML/CAM++ weights automatically — no HuggingFace token required.)*

### 3. Configure Your Notion Database

1. Connect the official **Notion MCP** plugin/server in your AI client.
2. Copy the example config and fill in your Notion podcast database IDs (or simply ask your agent to discover your Notion database on the first run):

```bash
cp config/notion.example.json config/notion.json
```

`config/notion.json` is gitignored so your Notion database IDs stay strictly local.

### 4. Use It

Just drop any podcast link into your AI agent:

> "Process this podcast with `podcast-to-notion` and sync it to my Notion database: `https://www.xiaoyuzhoufm.com/episode/...`"

---

## Standalone CLI Reference

```bash
# 1. Ingest episode metadata, shownotes, and audio
.venv/bin/python -m podcast_pipeline.ingest "<PODCAST_URL_OR_AUDIO_PATH>"

# 2. Run local speaker diarization + MLX Qwen3-ASR transcription
.venv/bin/python -m podcast_pipeline.transcribe "episodes/<episode_id>"

# Optional: force pure-MLX Sortformer v2.1 diarizer (<= 4 speakers)
.venv/bin/python -m podcast_pipeline.transcribe "episodes/<episode_id>" --backend sortformer

# 3. After writing episodes/<episode_id>/notes.json, render Notion Markdown + chunks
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
├── README.md                          # Documentation & setup guide
├── LICENSE                            # MIT License
├── pyproject.toml                     # uv / Hatchling package config
├── config/
│   └── notion.example.json            # Sanitized Notion database config template
├── prompts/
│   └── podwise_synthesis.md           # Agent synthesis, proofreading & EN-ZH translation spec
├── docs/
│   └── podwise-notion-spec.md         # Exact Notion-flavored Markdown & chunking spec
├── src/podcast_pipeline/
│   ├── __init__.py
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

- **macOS on Apple Silicon** (M1/M2/M3/M4/M5; 16 GB+ unified memory recommended)
- **Python 3.11–3.13** (managed automatically via `uv`)
- **Notion MCP** connected in your AI agent for automatic Notion publishing (local Markdown output works offline without Notion)

---

## License

[MIT](./LICENSE)
