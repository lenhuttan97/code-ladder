"""Solutions for the exercises."""
from collections.abc import Mapping
from pathlib import Path

from settings import ConfigError


def parse_env_file(text: str) -> dict[str, str]:
    """Exercise 1: KEY=value lines; blank lines and comments are ignored."""
    values = {}
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, value = line.partition("=")
        if not separator:
            raise ConfigError(f"line {number}: expected KEY=value")
        values[key.strip()] = value.strip().strip("'\"")
    return values


def merged(env_file: Mapping[str, str], env: Mapping[str, str]) -> dict[str, str]:
    """Exercise 2: a real environment variable wins over the file."""
    return {**env_file, **env}


def read_secret(env: Mapping[str, str], name: str) -> str:
    """Exercise 3: NAME_FILE points to a file that holds the secret."""
    if path := env.get(f"{name}_FILE"):
        return Path(path).read_text(encoding="utf-8").strip()
    if value := env.get(name):
        return value
    raise ConfigError(f"{name} or {name}_FILE is missing")
