---
name: podcast-to-notion
description: >-
  Local-first Apple Silicon Podwise-style podcast automation skill. Use when the
  user shares a podcast episode link (Xiaoyuzhou, Apple Podcasts, RSS, Spotify,
  YouTube) or local audio file and wants full speaker-diarized transcription
  (local MLX + CoreML, zero external ASR/LLM APIs), optional English-Chinese
  bilingual translation, Podwise-style structured notes (Summary, Takeaways, Q&A,
  Keywords, Highlights, Mindmap, chaptered Transcript), and direct Notion sync
  via Notion MCP.
license: MIT
compatibility: macOS Apple Silicon (M1-M5), Python 3.12+, Notion MCP
---

# Podcast to Notion (Local-First Podwise Pipeline)

Run a complete, zero-external-API podcast processing pipeline on Apple Silicon Macs:

```text
Podcast URL / Audio
  ─▶ 1. Ingest metadata, shownotes & audio (stdlib Python)
  ─▶ 2. Diarize & transcribe locally (Senko CoreML + MLX Qwen3-ASR)
  ─▶ 3. Proofread, translate (EN→ZH when applicable) & synthesize Podwise notes (Agent)
  ─▶ 4. Render exact Notion-flavored Markdown + <=9,000-char chunks (stdlib Python)
  ─▶ 5. Sync to Notion podcast database via Notion MCP
```

All commands below run from the skill root directory (`SKILL_DIR`).

---

## Prerequisites & First-Time Setup

### 1. Local Python Environment (Zero Sudo)
If `.venv/` does not exist inside `SKILL_DIR`, install `uv` (via Homebrew on macOS, or see [Astral's uv installation guide](https://docs.astral.sh/uv/getting-started/installation/)) and bootstrap the environment once:

```bash
cd "<SKILL_DIR>"
command -v uv >/dev/null || brew install uv
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -e .
```

*(Optional: for YouTube URLs, also run `uv pip install --python .venv/bin/python ".[youtube]"`.)*

### 2. Notion Database Configuration (`config/notion.json`)
Check whether `<SKILL_DIR>/config/notion.json` exists:
- **If it exists:** Read `data_source_id`, `data_source_url`, and `database_name` from it.
- **If it does not exist:**
  1. Search the user's Notion workspace via Notion MCP (`notion-search` for `"Podwise"` or `"Podcast"`) to find their existing podcast database, or ask which Notion database/parent page to use.
  2. Fetch the database via `notion-fetch` to obtain its `database_id` and `collection://...` `data_source_url` (and `data_source_id`).
  3. Copy [`config/notion.example.json`](./config/notion.example.json) to `config/notion.json` (gitignored) and populate `database_name`, `database_id`, `data_source_id`, and `data_source_url`.

---

## Step-by-Step Execution Runbook

### Stage 1: Ingest Metadata, Shownotes & Audio
Run the multi-platform ingestor (automatically extracts URLs from raw share text, strips Xiaoyuzhou `?s=` tracking tokens, parses shownotes speakers/chapters, and downloads audio):

```bash
cd "<SKILL_DIR>"
.venv/bin/python -m podcast_pipeline.ingest "<PODCAST_URL_OR_LOCAL_AUDIO>"
```

Outputs in `episodes/<episode_id>/`:
- `metadata.json` (canonical URL, show/episode title, publish date, cover URL, language hint, shownotes speakers & timestamped chapters)
- `shownotes.md`
- `audio.<ext>`

### Stage 2: Local Speaker Diarization & ASR (Apple Silicon MLX + CoreML)
Run local diarization (`Senko` CoreML Pyannote VAD + CAM++, zero HuggingFace token) + turn-aware batched ASR (`mlx-community/Qwen3-ASR-1.7B-8bit`):

```bash
cd "<SKILL_DIR>"
.venv/bin/python -m podcast_pipeline.transcribe "episodes/<episode_id>"
```

*(Tip: use `--backend sortformer` as an alternative pure-MLX diarizer for ≤4-speaker interviews. Never scrape raw URLs or metadata into `--hotwords`.)*

Outputs in `episodes/<episode_id>/`:
- `audio_16k.wav` (normalized via macOS `/usr/bin/afconvert` with `ffmpeg` fallback)
- `diarization.json`
- `transcript_raw.json` & `transcript_raw.md`

**Spot-check before moving on:** Verify `transcript_raw.md` covers the full episode duration (start, middle, and outro) and separates speakers cleanly.

### Stage 3: Agent Proofreading, Bilingual Translation & Podwise Synthesis
Read [`prompts/podwise_synthesis.md`](./prompts/podwise_synthesis.md) for the full quality bar and JSON schema, then produce `episodes/<episode_id>/notes.json`:

1. **Detect Mode:**
   - **Chinese / Mandarin episodes** (even with minor English brand/tech code-switching): `"is_bilingual": false` → single-language proofread Simplified Chinese.
   - **English or true bilingual episodes**: `"is_bilingual": true` → full paired English + Simplified Chinese across **every** section and speaker turn (rendered automatically with Notion's `purple_bg` highlight).
2. **Resolve Real Speaker Names:** Map `Speaker 1`/`Speaker 2` to real host/guest names using `shownotes.md` and opening introductions.
3. **Lossless ASR Proofreading:** Correct homophones, brand names, and jargon using `shownotes.md` and context — never summarize away or drop transcript turns. For long episodes (100+ turns), load `transcript_raw.json` via a small script to apply surgical proofreading + chapter grouping losslessly rather than hand-retyping tens of thousands of characters.
4. **Author All 6 Structured Sections:**
   - `summary` (1–3 dense paragraphs)
   - `takeaways` (8–12 concrete, high-signal bullets)
   - `qas` (10–18 substantive Q&A pairs, grounded strictly in the transcript)
   - `keywords` (10–25 contextual terms/glossary entries)
   - `highlights` (8–15 verbatim quotes with exact `HH:MM:SS` timestamps)
   - `mindmap` (2–5 Parts → Chapters → flat bullets; strictly 2 toggle levels)
   - `chapters` (aligned to shownotes chapters or 6–15 logical chapters, each with a concrete 2–4 sentence `summary` and full chronological `turns[]`)

### Stage 4: Render Notion-Flavored Markdown & Upload Chunks
Run the stdlib renderer to generate `final_podwise.md`, `notion_payload.json`, and `notion_chunks/chunk_*.md` (each `<= 9,000` chars, cleanly split on section/chapter/turn boundaries with KaTeX `$` and XML `<` escaping):

```bash
cd "<SKILL_DIR>"
.venv/bin/python -m podcast_pipeline.render_notion_md \
  --metadata "episodes/<episode_id>/metadata.json" \
  --notes "episodes/<episode_id>/notes.json" \
  --out-dir "episodes/<episode_id>"
```

See [`docs/podwise-notion-spec.md`](./docs/podwise-notion-spec.md) for the full Notion-flavored Markdown layout specification.

### Stage 5: Sync to Notion via Notion MCP
1. **Check Notion Markdown Spec & Deduplicate:**
   - Fetch `notion://docs/notion-flavored-markdown-spec` via `notion-fetch` (required by Notion MCP before writing).
   - Search the target database (`notion-search` with `data_source_url` from `notion_payload.json`) to avoid creating duplicate pages.
2. **Create Page:**
   - Call `notion-create-pages` (`allow_async: false`) with:
     - `parent`: `{"type": "data_source_id", "data_source_id": "<from notion_payload.json>"}`
     - `pages`: single item with `icon` (external cover URL), `properties` = `mcp_safe_properties` (`Episode`, `Podcast`, `Link` — avoids `:`/space key coercion in some MCP tool serializers), and `content` = `chunk_01_main.md` (or minimal `<audio>` + `<table-of-contents>` header if chunk 1 is large).
3. **Append Remaining Chunks Sequentially:**
   - For each remaining file in `notion_chunks/` in order (`chunk_02_main_cont.md`, `chunk_03_transcript.md`, ...), call `notion-update-page` with `allow_async: false`, `page_id` = created page ID, `command: "insert_content"`, `position: {"type": "end"}`, and exact verbatim chunk text.
   - *(Note: If your current model's `call_mcp_tool` runtime has trouble serializing nested objects inside `Arguments`, delegate Stage 5 to a subagent with `EnableMCPTools: true` that reads `notion_payload.json` and `notion_chunks/*` verbatim.)*
4. **Verify Live Page:**
   - Fetch the created page via `notion-fetch` to confirm zero truncation (`truncated: false`), intact audio embed, TOC, all 7 headings, and full closing outro.

---

## Validation & Self-Tests

Verify the local toolchain at any time:

```bash
cd "<SKILL_DIR>"
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m podcast_pipeline.render_notion_md --self-test
```
