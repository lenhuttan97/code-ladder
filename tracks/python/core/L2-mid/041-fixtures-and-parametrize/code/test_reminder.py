import time
from types import SimpleNamespace

import pytest

import reminder


@pytest.mark.parametrize(("hour", "part"), [(11, "sáng"), (12, "chiều")])
def test_greeting(monkeypatch, hour, part):
    monkeypatch.setattr(time, "localtime", lambda: SimpleNamespace(tm_hour=hour))
    monkeypatch.setenv("USER_NAME", "Lan")
    assert reminder.greeting() == f"Chào buổi {part}, Lan"


def test_default_name(monkeypatch):
    monkeypatch.delenv("USER_NAME", raising=False)
    assert reminder.greeting().endswith("bạn")


@pytest.mark.parametrize(("stock", "expected"), [(2, "sắp hết hàng\n"), (3, "")])
def test_warning(capsys, stock, expected):
    reminder.warn_if_low(stock)
    assert capsys.readouterr().out == expected
