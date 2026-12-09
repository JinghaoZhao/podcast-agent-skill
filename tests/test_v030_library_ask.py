"""Offline tests for Cross-Episode Ask Your Library (`ask_library`, `podcast-agent ask`)."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from podcast_pipeline import cli
from podcast_pipeline.synthesize import (
    LLMConfig,
    ask_library,
    retrieve_library_context,
)


def _sample_episode_records() -> list[dict]:
    return [
        {
            "episode_id": "ep_en_mlx",
            "metadata": {
                "title": "Inside Apple Silicon & Local AI Audio",
                "podcast_title": "Silicon & Signal",
            },
            "notes": {
                "summary": "Deep dive on local MLX ASR and CoreML Senko diarization without HF_TOKEN.",
                "takeaways": [
                    "Senko CoreML eliminates gated HF_TOKEN requirements for speaker diarization.",
                    "Exporting clean Markdown straight into Obsidian avoids SaaS lock-in.",
                ],
                "chapters": [
                    {
                        "title": "Local Audio Stack",
                        "start": 495.0,
                        "turns": [
                            {
                                "speaker": "Alex",
                                "start": 495.0,
                                "end": 512.0,
                                "text": "Using Senko CoreML and MLX Qwen3-ASR keeps audio 100% local and fast.",
                            }
                        ],
                    }
                ],
            },
        },
        {
            "episode_id": "ep_zh_ollama",
            "metadata": {
                "title": "本地大模型推理实战：Ollama 与 Obsidian 播客知识库",
                "podcast_title": "硬件与算法",
            },
            "notes": {
                "summary": "实战复盘如何在本地用 Ollama 和 Obsidian 搭建播客笔记工作流。",
                "takeaways": [
                    "本地运行 Ollama 合成播客笔记，无需云端订阅费用。",
                    "配合 Obsidian 和 Anki 导出可将播客沉淀为长期知识库。",
                ],
                "chapters": [
                    {
                        "title": "Ollama 与 Obsidian 联动",
                        "start": 310.0,
                        "turns": [
                            {
                                "speaker": "林舟",
                                "start": 310.0,
                                "end": 328.0,
                                "text": "本地部署 Ollama 后，播客转写和 Obsidian 笔记生成完全离线运行。",
                            }
                        ],
                    }
                ],
            },
        },
    ]


class TestLibraryRetrievalAndAsk(unittest.TestCase):
    def test_retrieve_library_context_spans_multiple_episodes(self) -> None:
        episodes = _sample_episode_records()
        ctx = retrieve_library_context(
            episodes,
            "local Obsidian MLX Ollama podcast notes",
            top_k=6,
            max_per_episode=2,
        )
        self.assertGreater(len(ctx), 0)
        ep_ids = {c["episode_id"] for c in ctx}
        self.assertGreaterEqual(len(ep_ids), 2, f"Expected citations from >=2 episodes, got {ep_ids}")

    def test_ask_library_grounded_en_and_zh(self) -> None:
        episodes = _sample_episode_records()
        res_en = ask_library(episodes, "Why use Senko and local Ollama instead of cloud APIs?", llm="none")
        self.assertEqual(res_en["mode"], "grounded")
        self.assertEqual(res_en["scope"], "library")
        self.assertEqual(res_en["episodes_searched"], 2)
        self.assertGreater(len(res_en["citations"]), 0)

        res_zh = ask_library(episodes, "本地部署 Ollama 和 Obsidian 播客笔记有什么优势？", llm="none")
        self.assertEqual(res_zh["mode"], "grounded")
        self.assertIn("播客库", res_zh["answer"])
        self.assertGreater(len(res_zh["citations"]), 0)

    def test_ask_library_mocked_llm_mode(self) -> None:
        episodes = _sample_episode_records()
        calls: list[tuple[str, str]] = []

        def fake_caller(config: LLMConfig, sys_prompt: str, user_prompt: str, **kwargs):
            calls.append((sys_prompt, user_prompt))
            return "Senko avoids HF tokens [00:08:15] while Ollama stays offline [00:05:10]."

        res = ask_library(
            episodes,
            "How do these episodes stay offline?",
            llm="ollama:qwen3:8b",
            llm_caller=fake_caller,
        )
        self.assertEqual(res["mode"], "llm")
        self.assertEqual(res["scope"], "library")
        self.assertIn("Senko", res["answer"])
        self.assertEqual(len(calls), 1)

    def test_cli_ask_disk_library_and_single_episode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rec in _sample_episode_records():
                ep_dir = root / rec["episode_id"]
                ep_dir.mkdir(parents=True)
                (ep_dir / "metadata.json").write_text(json.dumps(rec["metadata"], ensure_ascii=False), encoding="utf-8")
                (ep_dir / "notes.json").write_text(json.dumps(rec["notes"], ensure_ascii=False), encoding="utf-8")

            buf_lib = io.StringIO()
            with redirect_stdout(buf_lib):
                rc_lib = cli.main(
                    ["ask", "local Apple Silicon MLX", "--episodes-dir", str(root), "--llm", "none", "--json"]
                )
            self.assertEqual(rc_lib, 0)
            lib_data = json.loads(buf_lib.getvalue())
            self.assertEqual(lib_data["scope"], "library")
            self.assertEqual(lib_data["episodes_searched"], 2)

            buf_ep = io.StringIO()
            with redirect_stdout(buf_ep):
                rc_ep = cli.main(
                    [
                        "ask",
                        "Senko CoreML",
                        "--episode",
                        "ep_en_mlx",
                        "--episodes-dir",
                        str(root),
                        "--llm",
                        "none",
                        "--json",
                    ]
                )
            self.assertEqual(rc_ep, 0)
            ep_data = json.loads(buf_ep.getvalue())
            self.assertEqual(ep_data["scope"], "episode")
            self.assertEqual(ep_data["episode_id"], "ep_en_mlx")


if __name__ == "__main__":
    unittest.main()
