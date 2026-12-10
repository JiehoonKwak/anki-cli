from __future__ import annotations

from pathlib import Path

from anki.collection import Collection

from anki_cli.card import parse_meta_json
from anki_cli.cli import note_field, upsert_job
from anki_cli.headless import HeadlessClient
from anki_cli.schema import build_upsert_job, detect_created_by


def test_detect_created_by_reads_harness_session_env():
    env = {
        "ANTIGRAVITY_CONVERSATION_ID": "772000e1-a6e7-4f72-8040-ea7cafc7eb8c",
        "ANTIGRAVITY_MODEL": "gemini-4-neon-high",
        "SWITCHBOARD_ISSUE": "42",
    }
    info = detect_created_by(
        cwd="/tmp/example-project",
        origin_context="Clarified collider vs confounder while reading chapter 6",
        env=env,
    )
    assert info["agent"] == "agy"
    assert info["session_id"] == "772000e1-a6e7-4f72-8040-ea7cafc7eb8c"
    assert info["session_ref"].endswith(":agy:772000e1-a6e7-4f72-8040-ea7cafc7eb8c")
    assert info["model"] == "gemini-4-neon-high"
    assert info["cwd"] == "/tmp/example-project"
    assert info["task"] == "switchboard#42"
    assert info["context"] == "Clarified collider vs confounder while reading chapter 6"


def test_upsert_preserves_original_origin_and_records_last_updated(tmp_path: Path):
    col_path = tmp_path / "collection.anki2"
    Collection(str(col_path)).close()
    client = HeadlessClient(col_path)
    try:
        first = build_upsert_job(
            deck="Deck",
            external_id="concept:collider",
            front="Collider는 무엇인가?",
            back="두 원인이 합류하는 변수",
            origin_context="Ch. 6 causal DAG discussion",
            origin_cwd="/tmp/stats",
            env={"CODEX_THREAD_ID": "thread-initial-001"},
        )
        upsert_job(client, first)

        second = build_upsert_job(
            deck="Deck",
            external_id="concept:collider",
            front="Collider를 통제(conditioning)하면 왜 편향이 생기나?",
            back="닫혀 있던 경로가 열려 허위 상관이 생기기 때문",
            origin_cwd="/tmp/review",
            env={"CLAUDE_CODE_SESSION_ID": "claude-edit-002"},
        )
        upsert_job(client, second)

        notes = client.notes_info(query="note:AnkiCLI-Basic-v1")
        assert len(notes) == 1
        meta = parse_meta_json(note_field(notes[0], "MetaJSON"))
        assert meta["origin"]["agent"] == "codex"
        assert meta["origin"]["session_id"] == "thread-initial-001"
        assert meta["origin"]["context"] == "Ch. 6 causal DAG discussion"
        assert meta["origin"]["cwd"] == "/tmp/stats"
        assert meta["last_updated_by"]["agent"] == "claude"
        assert meta["last_updated_by"]["session_id"] == "claude-edit-002"
        assert meta["updated_at"] == second["created_at"]
    finally:
        client.close()
