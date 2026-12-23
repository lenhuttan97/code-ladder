import anthropic

from fake_claude import FakeClaude, message
from rag import MODEL
from retrieve import search

QUESTION = "Củ sạc được bảo hành bao lâu?"
hits = search(QUESTION)
documents = [
    {
        "type": "document",
        "source": {"type": "text", "media_type": "text/plain", "data": text},
        "title": source,
        "citations": {"enabled": True},
    }
    for _, source, text in hits
]

fragment = "Phụ kiện như cáp và củ sạc được 6 tháng."
start = hits[0][2].index(fragment)
scripted = {
    "type": "text",
    "text": "Củ sạc được bảo hành 6 tháng.",
    "citations": [{
        "type": "char_location", "cited_text": fragment, "document_index": 0,
        "document_title": hits[0][1], "start_char_index": start, "end_char_index": start + len(fragment),
    }],
}

with FakeClaude([message(scripted)]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model=MODEL,
        max_tokens=500,
        messages=[{"role": "user", "content": documents + [{"type": "text", "text": QUESTION}]}],
    )

for block in response.content:
    print(block.text)
    for citation in block.citations or []:
        original = hits[citation.document_index][2]
        print(f"  nguồn: {citation.document_title}")
        print(f"  trích: {original[citation.start_char_index:citation.end_char_index]}")
