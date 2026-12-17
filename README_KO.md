<div align="center">

<img src="./assets/social-preview.png" alt="Podcast Agent Skill — 로컬 우선 범용 팟캐스트 AI Agent Skill" width="100%" />

# Podcast Agent Skill

**Claude Code, Antigravity, Codex, Cursor, OpenClaw용 범용 로컬 우선 팟캐스트 AI Agent Skill. 15개 이상의 팟캐스트 플랫폼 입력, 초고속 로컬 전사(MLX / faster-whisper), 9개 언어 이중언어 구조화 노트, 라이브러리 전체 Q&A, 11개 PKM/학습 내보내기(Obsidian, Notion, Readwise, Logseq, Tana, Anki, Markdown, SRT/VTT, HTML)를 한 번에 처리합니다.**

[English](./README.md) | [简体中文](./README_CN.md) | [日本語](./README_JA.md) | **한국어**

</div>

> `podcast-to-notion-skill`에서 **`podcast-agent-skill` (`v0.2.0`)**으로 확장·개명되었습니다(기존 GitHub 링크는 자동 301 리다이렉트). 시각적 웹 리더, macOS 앱, Docker, iOS 앱을 원하시면 형제 프로젝트 **[PodLocal](https://github.com/JinghaoZhao/podlocal)**([기기 선택](https://podlocal.madvincent.app/ko/#start))을 확인해 보세요.

## 원클릭 설치

```bash
npx skills add JinghaoZhao/podcast-agent-skill -g
```

## 핵심 기능
- **15+ 글로벌 팟캐스트 입력 + iTunes 검색**: Apple Podcasts, Spotify, Overcast, Pocket Casts, Castro, Substack, Snipd, YouTube, Xiaoyuzhou, RSS/OPML, 로컬 오디오.
- **11가지 내보내기**: Obsidian, Notion(MCP + REST API), Readwise(API + CSV), Logseq, Tana, Anki 플래시카드(`.tsv`), Clean Markdown(Bear / Apple Notes / Craft), SRT/VTT 이중언어 자막, HTML, JSON.
- **크로스 플랫폼 로컬 음성 인식**: Apple Silicon은 MLX + CoreML Senko(56분 오디오 약 45초, `HF_TOKEN` 불필요), Linux/Windows는 `faster-whisper` 자동 지원.
- **추가 API 키 없는 호스트 에이전트 요약 + 14개 AI 플랫폼 지원**: Ollama, Gemini Free Tier, Groq, OpenRouter, OpenAI, Claude, DeepSeek 등.
- **9개 언어 이중언어 모드 (`--target-lang ko` 등)**: 외국어 팟캐스트 학습 및 Anki 카드 자동 생성에 최적화되어 있습니다.
