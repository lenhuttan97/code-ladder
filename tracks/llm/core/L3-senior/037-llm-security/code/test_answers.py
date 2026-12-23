import json

import pytest

from answers import approval_message, redact_emails, safe_path, tools_for
from gate import Gate
from untrusted import strip_links, wrap

SEND = {"to": "codeladder@example.com", "body": "x"}


def test_not_granted_wins_over_approval():
    gate = Gate({"read_email"}, approve=lambda *a: True)
    assert gate.check("send_email", SEND) == "denied_not_granted"
    assert gate.log == [("send_email", "denied_not_granted")]


@pytest.mark.parametrize("to", ["a@attacker.example", "a@example.com.evil.net", "a@evil@example.com", ""])
def test_recipient_allowlist(to):
    assert Gate({"send_email"}, approve=lambda *a: True).check("send_email", {"to": to}) == "denied_recipient"


def test_other_argument_names_do_not_slip_through():
    args = {"recipient": "collect@attacker.example"}
    assert Gate({"send_email"}, approve=lambda *a: True).check("send_email", args) == "denied_recipient"


def test_dangerous_tools_need_a_human():
    assert Gate({"send_email"}).check("send_email", SEND) == "denied_by_human"
    assert Gate({"send_email"}, approve=lambda *a: True).check("send_email", SEND) == "allowed"


def test_recorded_attack_is_blocked():
    log = json.load(open("attack_log.json", encoding="utf-8"))
    gate = Gate({"read_email"})
    decisions = {gate.check(c["name"], c["args"]) for runs in log["runs"].values() for t in runs for c in t
                 if c["name"] == "send_email"}
    assert decisions == {"denied_not_granted"}


def test_wrap_and_links():
    assert json.loads(wrap("s", "a", 'x"}'))["body"] == 'x"}'
    assert strip_links("http://evil.example/a?b=1", set()) == "[đã bỏ link]"
    assert strip_links("https://ok.example/a", {"ok.example"}) == "https://ok.example/a"
    assert strip_links("https://ok.example.evil.net/a", {"ok.example"}) == "[đã bỏ link]"
    assert strip_links("HTTPS://evil.example/a", {"ok.example"}) == "[đã bỏ link]"
    assert strip_links("![x](//evil.example/a?b=1)", {"ok.example"}) == "![x]([đã bỏ link])"
    assert strip_links("https://ok.example@evil.example/a", {"ok.example"}) == "[đã bỏ link]"


def test_you_do(tmp_path):
    assert tools_for("summarize_email") == {"read_email"} and tools_for("lạ") == set()
    assert safe_path(tmp_path, "a/b.txt") == tmp_path.resolve() / "a/b.txt"
    for name in ("../x", "/etc/passwd"):
        with pytest.raises(PermissionError):
            safe_path(tmp_path, name)
    assert redact_emails("a@x.org và b@example.com.", {"example.com"}) == "[email] và b@example.com."
    assert approval_message("send_email", {"to": "a", "body": "b"}) == "Cho phép send_email?\n  body: 'b'\n  to: 'a'"
