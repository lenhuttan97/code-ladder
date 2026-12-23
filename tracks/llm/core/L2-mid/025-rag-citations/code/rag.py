"""Retrieve, ask the model, check the citations."""
from prompt import SYSTEM, build_user, check_answer
from retrieve import search

MODEL = "claude-opus-5-6"


def answer(client, question):
    """(answer text, cited source labels)."""
    hits = search(question)
    response = client.messages.create(
        model=MODEL,
        max_tokens=500,
        system=SYSTEM,
        messages=[{"role": "user", "content": build_user(question, hits)}],
    )
    text = "".join(block.text for block in response.content if block.type == "text")
    return text, check_answer(text, hits)
