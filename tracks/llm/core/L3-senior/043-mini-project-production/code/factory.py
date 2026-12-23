import anthropic

from app import create_app
from assistant import Assistant
from budget import Budget
from shop import Shop

KEYS = {"demo-key-code-ladder": "code_ladder", "demo-key-b": "customer_b", "demo-key-operator": "operator"}


def build(base_url: str, model: str = "claude-haiku-5-5", limit_usd: float = 0.01):
    """Chỉ dùng cho demo và test: khóa giả viết trong code."""
    client = anthropic.Anthropic(base_url=base_url, api_key="fake-key", timeout=600, max_retries=0)
    assistant = Assistant(client, Shop(), Budget(limit_usd), model)
    return create_app(assistant, KEYS), assistant
