---
name: podcast-agent-skill
description: >-
  Universal local-first AI Agent Skill for podcasts (Claude Code, Antigravity,
  Codex, Cursor, OpenClaw). Use when the user shares any podcast link (Apple
  Podcasts, Spotify, Overcast, Pocket Casts, Castro, Substack, Podbean,
  Castbox, Transistor, Buzzsprout, Snipd, YouTube, Xiaoyuzhou, RSS/OPML, or
  local audio) or wants to search podcasts, run fast local speaker-diarized
  transcription (75x RT Apple Silicon MLX+CoreML or cross-platform
  faster-whisper, zero ASR API keys, zero HF_TOKEN), synthesize Podwise-style
  structured & 9-language bilingual notes (using the host agent with zero extra
  LLM keys, or any of 14 local/cloud AI providers), ask cross-episode
  timestamp-cited questions, and export to Obsidian, Notion (MCP or REST API),
  Readwise, Logseq, Tana, Anki, Markdown, SRT/VTT, HTML, or JSON.
license: MIT
compatibility: macOS Apple Silicon (M1-M5 MLX+CoreML) & Linux/Windows/Intel (faster-whisper), Python 3.11-3.13
---

# Podcast Agent Skill (Universal Local-First Podcast Pipeline)

Turn any podcast episode — from **15+ global and Chinese podcast platforms** — into structured notes, **9-language bilingual transcripts**, cross-episode cited Q&A, and exports to **11 PKM & study targets** (`Obsidian`, `Notion`, `Readwise`, `Logseq`, `Tana`, `Anki`, `Bear/Apple Notes Markdown`, `SRT`, `VTT`, `HTML`, `JSON`) directly from your AI coding agent (**Claude Code, Antigravity, Codex, Cursor, OpenClaw**).

> Looking for a visual Web Reader, double-click macOS App, Docker Compose self-hosting, or native SwiftUI iOS client? Check out sibling flagship repo **[PodLocal](https://github.com/JinghaoZhao/podlocal)** (Live Demo: https://zhaojinghao.com/podlocal/).

---

## Quick Capabilities

- **15+ Podcast Inputs + Built-in Discovery**:
  - Live Apple iTunes podcast search (`podcast-agent search "<query>"`) & RSS episode previews (`--episodes`).
  - Direct episode URL resolution: **Apple Podcasts**, **Spotify** (oEmbed → RSS), **Overcast**, **Pocket Casts**, **Castro**, **Substack Podcasts**, **Podbean**, **Castbox**, **Transistor**, **Buzzsprout**, **Snipd** share links, **YouTube** (`yt-dlp`), **Xiaoyuzhou (小宇宙)** (auto-extracts URL from raw share text, strips `?s=`, parses shownotes chapters), **RSS / Atom**, **OPML** subscription imports, any webpage with JSON-LD `PodcastEpisode` / `<audio>` / `og:audio`, and local audio files.
- **Cross-Platform Local Acoustic Pipeline (Zero ASR API Keys, Zero `HF_TOKEN`)**:
  - **Apple Silicon (`--asr-backend mlx`, default on macOS arm64)**: `/usr/bin/afconvert` + `Senko` CoreML Pyannote VAD & CAM++ diarization (automatic pure-MLX Sortformer fallback) + `mlx-community/Qwen3-ASR-1.7B-8bit` (~45s for a 56-min episode, ~75× RT).
  - **Linux / Windows / Intel Mac (`--asr-backend faster-whisper`, automatic fallback)**: runs cleanly with `faster-whisper` (`int8` CPU / `float16` NVIDIA CUDA).
- **Zero-Extra-Key Host Agent Synthesis OR 14 Standalone AI Providers**:
  - **Host Agent Mode (Recommended inside Claude Code / Antigravity / Codex / Cursor)**: Run Stages 1–2 locally (`ingest` + `transcribe`), then synthesize `notes.json` directly using your active Agent context following `prompts/podwise_synthesis.md` — **zero extra LLM API keys required**!
  - **Standalone CLI / Batch Mode**: Supports **14 built-in AI platforms** (`ollama`, `gemini`, `groq`, `openrouter`, `openai`, `anthropic`, `xai`, `deepseek`, `together`, `mistral`, `siliconflow`, `lmstudio`, `vllm`, `custom`) via `~/.podlocal/config.json` or environment variables, plus `--llm none` for pure offline transcription.
- **Universal 9-Language Bilingual Mode (`--target-lang`)**:
  - Choose `none` (monolingual), `en`, `zh`, `ja`, `ko`, `es`, `fr`, `de`, or `pt`.
- **11 Output Targets (`--export`)**:
  - `obsidian` (YAML frontmatter, callouts, `[[wiki-links]]`, nested mindmap)
  - `notion-md` / `notion-api` (Podwise Notion-flavored Markdown with `purple_bg`, `<audio>`, `<toggle>`, `<callout>`, KaTeX `$` & XML `<` escaping, `≤9,000`-char chunks for Notion MCP, plus optional direct REST API)
  - `readwise-csv` / `readwise-api` (official Readwise Highlights CSV or direct API via `READWISE_TOKEN`)
  - `logseq` (`property:: value` outliner + collapsed transcript)
  - `tana` (`%%tana%%` `#podcast` supertag)
  - `anki` (Anki 2.1.54+ `.tsv` flashcards from Glossary + Q&As + Bilingual Highlights)
  - `markdown` (Clean GFM for Bear, Apple Notes, Craft, Capacities, Heptabase, Joplin)
  - `srt`, `vtt` (speaker-prefixed & optional bilingual subtitles)
  - `html` (single-file offline Light/Dark reader), `json`
- **Cross-Episode "Ask Your Library" RAG**:
  - `podcast-agent ask "<question>"` searches across all processed episodes with bilingual EN+CJK BM25 + optional LLM synthesis and returns grounded `[MM:SS]` timestamp citations.

---

## Standard Agent Execution Workflow

### Step 0: Resolve Environment
Locate the skill root containing `pyproject.toml`, `src/podcast_pipeline/`, and `prompts/podwise_synthesis.md`. Run commands with `PYTHONPATH=src` using the repo's `.venv/bin/python` (or `uv run` / installed `podcast-agent`).

### Step 1: Discover or Ingest Episode
```bash
# Optional: search podcasts via Apple iTunes
PYTHONPATH=src python -m podcast_pipeline search "Acquired" --country us

# Ingest any supported URL or local audio file
PYTHONPATH=src python -m podcast_pipeline.ingest "<url_or_audio_path>" --out episodes/
```
Outputs `episodes/<episode_id>/metadata.json` + downloaded audio file.

### Step 2: Local Diarization + Transcription (Zero API Keys)
```bash
PYTHONPATH=src python -m podcast_pipeline.transcribe episodes/<episode_id>
```
Auto-selects Apple Silicon MLX+CoreML (`~75× RT`) or cross-platform `faster-whisper`, writing `transcript.json` and `transcript_prompt.md`.

### Step 3: Synthesize Structured Notes (Choose A or B)
- **Option A — Host Agent Synthesis (Zero Extra LLM Key)**: Read `episodes/<episode_id>/metadata.json`, `episodes/<episode_id>/transcript_prompt.md`, and `prompts/podwise_synthesis.md`. Generate `episodes/<episode_id>/notes.json` (7 sections: Summary, Takeaways, Q&A, Keywords/Glossary, Highlights, 2-level Mindmap, Chaptered Transcript; add target-language translations if the user requested bilingual mode).
- **Option B — Automated LLM / Local Ollama / 14 AI Providers**:
```bash
PYTHONPATH=src python -m podcast_pipeline run "<url_or_audio_path>" \
  --llm auto \
  --target-lang none \
  --export obsidian,notion-md,anki,readwise-csv,srt
```

### Step 4: Export to User's Preferred Platform(s)
```bash
# Export to any combination of the 11 supported targets (or `all-pkm`)
PYTHONPATH=src python -m podcast_pipeline export episodes/<episode_id> \
  --format obsidian,notion-md,readwise-csv,logseq,tana,anki,markdown,srt,vtt,html
```
- **If exporting to Notion via Notion MCP**:
  1. Run `PYTHONPATH=src python -m podcast_pipeline.render_notion_md episodes/<episode_id>` to produce `final_podwise.md` and `notion_chunks/chunk_*.md` (every chunk safely `<= 9,000` chars with `$` and `<` escaped).
  2. Discover the target Notion database/parent page dynamically via Notion MCP `notion-search` (never hardcode database IDs).
  3. Create the page with `chunk_01.md` and append subsequent chunks via `notion-update-page` (`insert_content_after`).
- **If exporting to Obsidian / Logseq / Anki / Readwise / Tana / Bear / SRT**:
  - Save the generated artifact directly into the user's vault/folder or return the file paths cleanly.

### Step 5: RSS / OPML Automation & Library Q&A
```bash
# Import OPML subscriptions & batch-process new episodes
PYTHONPATH=src python -m podcast_pipeline feed import subscriptions.opml
PYTHONPATH=src python -m podcast_pipeline watch --once --limit 1 --llm auto --export obsidian

# Query across your entire processed podcast library
PYTHONPATH=src python -m podcast_pipeline ask "What did guests say about local inference?"
```

---

## Guardrails
1. **Zero Hardcoded Secrets or IDs**: Never commit API keys, Notion database IDs, or personal tokens. Read secrets from environment variables or `~/.podlocal/config.json` (`0o600`).
2. **Escape Notion Markdown**: Always generate Notion payloads through `render_notion_md.py` or `exporters.py` so `$` (KaTeX) and `<` (XML) never break Notion MCP uploads.
3. **Honest Trade-Offs**: Multi-speaker diarization via Senko CoreML is native to Apple Silicon; Linux/Windows `faster-whisper` runs as a clean single-speaker track.
