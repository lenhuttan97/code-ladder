import anthropic
import pytest

from answers import append_note, keep_recent, needs_compaction, select_docs
from context import CLEARED, clear_tool_results, compact, estimate_tokens
from fake_claude import FakeClaude
from history import build_history
from notes import Notes
from subagent import research


def results(messages):
    return [b["content"] for m in messages if isinstance(m["content"], list)
            for b in m["content"] if b["type"] == "tool_result"]


def test_clear_keeps_newest_and_leaves_original():
    history = build_history()
    cleared = clear_tool_results(history, keep=1)
    assert results(cleared)[:2] == [CLEARED, CLEARED] and results(cleared)[2].startswith("# Bảo hành")
    assert results(history)[0].startswith("# Hoàn tiền")
    assert results(clear_tool_results(history, keep=0)) == [CLEARED] * 3
    assert estimate_tokens(cleared) < estimate_tokens(history)


def test_compact_replaces_history():
    with FakeClaude(["tóm tắt"]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        assert compact(client, "claude-haiku-5-5", build_history()) == [
            {"role": "user", "content": "<summary>tóm tắt</summary>"}]
    assert "toolu_3" in fake.requests[0]["body"]["messages"][0]["content"]


def test_subagent_only_sees_one_document():
    with FakeClaude(["ý"]) as fake:
        research(anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key"), "refund.md")
    sent = str(fake.requests[0]["body"]["messages"])
    assert "Hoàn tiền" in sent and "Bảo hành" not in sent


@pytest.mark.parametrize("name", ["../secret", "a/b", "/etc/passwd", ".."])
def test_notes_stay_in_their_folder(tmp_path, name):
    with pytest.raises(ValueError):
        Notes(tmp_path).write(name, "x")


def test_notes_round_trip(tmp_path):
    notes = Notes(tmp_path)
    notes.write("todo.md", "a")
    assert notes.read("todo.md") == "a" and notes.read("none.md") == "" and notes.names() == ["todo.md"]


def test_you_do(tmp_path):
    index = {"refund.md": "hoàn tiền", "shipping.md": "giao"}
    assert select_docs("Bao giờ HOÀN TIỀN?", index) == ["refund.md"]
    assert needs_compaction(800, 1000) and not needs_compaction(799, 1000)
    chat = [{"role": r, "content": str(i)} for i, r in enumerate(["user", "assistant"] * 3)]
    kept = keep_recent(chat, "s", 1)
    assert [m["role"] for m in kept] == ["user", "assistant"] and kept[0]["content"] == "<summary>s</summary>\n4"
    assert keep_recent(chat, "s", 0) == [{"role": "user", "content": "<summary>s</summary>"}]
    append_note(tmp_path / "n", "a\n")
    append_note(tmp_path / "n", "b")
    assert (tmp_path / "n").read_text() == "a\nb\n"
