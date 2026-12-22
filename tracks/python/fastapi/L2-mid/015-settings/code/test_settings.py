import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app import app
from settings import Settings, get_settings

REQUIRED = {"payment_url": "https://pay.example.com", "payment_key": "test"}


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    for name in ("ENVIRONMENT", "DATABASE_URL", "PAYMENT_URL", "PAYMENT_KEY", "PAGE_SIZE", "ALLOWED_ORIGINS"):
        monkeypatch.delenv(f"SHOP_{name}", raising=False)
    get_settings.cache_clear()


def test_reads_the_environment(monkeypatch):
    monkeypatch.setenv("SHOP_PAYMENT_URL", "https://pay.example.com")
    monkeypatch.setenv("SHOP_PAYMENT_KEY", "k")
    assert get_settings().page_size == 20
    assert get_settings() is get_settings()


def test_missing_values_fail_at_start():
    with pytest.raises(ValidationError) as caught:
        Settings()
    assert {problem["loc"][0] for problem in caught.value.errors()} == {"payment_url", "payment_key"}


def test_production_rules():
    with pytest.raises(ValidationError, match="production không được dùng SQLite"):
        Settings(**REQUIRED, environment="production")
    Settings(**REQUIRED, environment="production", database_url="postgresql://db/shop")


def test_secret_never_appears_in_text():
    settings = Settings(**REQUIRED | {"payment_key": "s3cret"})
    assert "s3cret" not in f"{settings!r} {settings.model_dump_json()}"


def test_endpoint_with_overridden_settings():
    app.dependency_overrides[get_settings] = lambda: Settings(**REQUIRED, page_size=5)
    try:
        assert TestClient(app).get("/config").json() == {"page_size": 5, "environment": "development"}
    finally:
        app.dependency_overrides.clear()
