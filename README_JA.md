<div align="center">

<img src="./assets/social-preview.png" alt="Podcast Agent Skill — ローカル優先の汎用ポッドキャスト AI Agent Skill" width="100%" />

# Podcast Agent Skill

**Claude Code・Antigravity・Codex・Cursor・OpenClaw 対応の汎用ローカル優先ポッドキャスト AI Agent Skill。15 以上のポッドキャストプラットフォームからローカル文字起こし（MLX / faster-whisper）、9 言語バイリンガル構造化ノート、エピソード横断 Q&A、11 種類の PKM エクスポート（Obsidian / Notion / Readwise / Logseq / Tana / Anki / Markdown / SRT / VTT / HTML）までを一気通貫で自動化します。**

[English](./README.md) | [简体中文](./README_CN.md) | **日本語** | [한국어](./README_KO.md)

</div>

> `podcast-to-notion-skill` から **`podcast-agent-skill` (`v0.2.0`)** へアップグレード・改名しました（旧 URL は自動で 301 リダイレクトされます）。Web UI・macOS アプリ・Docker・iOS アプリをお探しの場合は兄弟プロジェクト **[PodLocal](https://github.com/JinghaoZhao/podlocal)**（[端末を選ぶ](https://podlocal.madvincent.app/ja/#start)）もご覧ください。

## インストール（1 コマンド）

```bash
npx skills add JinghaoZhao/podcast-agent-skill -g
```

## 主な特徴
- **15 以上の入力ソース**: Apple Podcasts、Spotify、Overcast、Pocket Casts、Castro、Substack、Snipd、YouTube、Xiaoyuzhou、RSS/OPML、Apple iTunes 内蔵検索、ローカル音声。
- **11 種類の出力形式**: Obsidian、Notion（MCP + REST API）、Readwise（API + CSV）、Logseq、Tana、Anki 単語カード（`.tsv`）、Markdown（Bear / Apple Notes / Craft）、SRT/VTT バイリンガル字幕、HTML、JSON。
- **クロスプラットフォーム高速ローカル文字起こし**: Apple Silicon は MLX + CoreML Senko（56 分を約 45 秒・`HF_TOKEN` 不要）、Linux / Windows は `faster-whisper` に自動対応。
- **追加 API キー不要のホスト Agent 合成 + 14 種類の AI プロバイダー対応**: Ollama、Gemini Free Tier、Groq、OpenRouter、OpenAI、Claude、DeepSeek など。
- **9 言語バイリンガルモード (`--target-lang ja` 等)**: 英語ポッドキャストの日本語対訳学習や Anki カード自動生成に最適です。
