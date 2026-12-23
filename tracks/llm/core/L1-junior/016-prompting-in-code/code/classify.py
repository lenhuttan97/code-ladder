import anthropic

from fake_claude import FakeClaude
from prompts import LABELS, fingerprint, system_prompt, user_message


def classify(client: anthropic.Anthropic, text: str, version: int = 2) -> str:
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=200,
        system=system_prompt(version),
        messages=[{"role": "user", "content": user_message(text)}],
    )
    label = "".join(b.text for b in response.content if b.type == "text").strip()
    return label if label in LABELS else "other"


if __name__ == "__main__":
    with FakeClaude(["return", "Theo mình đây là đổi trả."]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        print(classify(client, "Giày bị rộng, đổi được không?"))
        print(classify(client, "Giày bị rộng, đổi được không?"), "(câu trả lời sai định dạng)")

    sent = fake.requests[0]["body"]
    print("phiên bản prompt:", fingerprint(sent["system"]))
    print(sent["messages"][0]["content"])
