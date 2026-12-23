import anthropic

from cachesim import CacheSim
from cost import cost
from fake_claude import FakeClaude
from policy import QUESTIONS, SYSTEM

MODEL = "claude-sonnet-5-6"


def system_blocks(style: str, turn: int) -> list:
    static = {"type": "text", "text": SYSTEM}
    if style == "không cache":
        return [static]
    static["cache_control"] = {"type": "ephemeral"}
    if style == "cache":
        return [static]
    return [{"type": "text", "text": f"Bây giờ là 10:00:0{turn}."}, static]  # giờ đứng trước phần tĩnh


def run(style: str) -> list:
    usages = []
    with FakeClaude([CacheSim()] * len(QUESTIONS)) as fake:  # một bộ nhớ cache chung cho ba lượt
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        for turn, question in enumerate(QUESTIONS):
            response = client.messages.create(
                model=MODEL, max_tokens=300, system=system_blocks(style, turn),
                messages=[{"role": "user", "content": question}])
            usages.append(response.usage.model_dump(exclude_none=True))
    return usages


if __name__ == "__main__":
    for style in ("không cache", "cache", "giờ đứng đầu"):
        usages = run(style)
        total = sum(cost(MODEL, usage) for usage in usages)
        print(f"{style}: tổng {total * 1000:.3f} USD cho 1.000 cuộc như vậy")
        for usage in usages:
            print(f"   mới {usage['input_tokens']:>5}  ghi {usage['cache_creation_input_tokens']:>5}"
                  f"  đọc {usage['cache_read_input_tokens']:>5}")
