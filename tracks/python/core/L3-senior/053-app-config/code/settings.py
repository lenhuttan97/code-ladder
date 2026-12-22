"""Read the configuration once, check all of it, and fail before serving anyone."""
import os
from collections.abc import Mapping
from dataclasses import dataclass, field

TRUE, FALSE = {"1", "true", "yes"}, {"0", "false", "no", ""}


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class Settings:
    environment: str
    database_url: str = field(repr=False)
    port: int = 8000
    debug: bool = False


def load(env: Mapping[str, str] = os.environ) -> Settings:
    problems = []

    environment = env.get("APP_ENV", "")
    if environment not in ("dev", "prod"):
        problems.append("APP_ENV must be dev or prod")

    database_url = env.get("DATABASE_URL", "")
    if not database_url:
        problems.append("DATABASE_URL is missing")

    port_text = env.get("PORT", "8000")
    port = int(port_text) if port_text.isdecimal() else 0
    if not 1 <= port <= 65535:
        problems.append(f"PORT must be 1-65535, got {port_text!r}")

    debug_text = env.get("DEBUG", "").lower()
    if debug_text not in TRUE | FALSE:
        problems.append(f"DEBUG must be true or false, got {debug_text!r}")
    debug = debug_text in TRUE
    if debug and environment == "prod":
        problems.append("DEBUG must be off in prod")

    if problems:
        raise ConfigError("; ".join(problems))
    return Settings(environment, database_url, port, debug)
