"""question -> vector -> nearest chunks -> model -> checked answer."""
from prompt import SYSTEM, build_user, cited_sources

MODEL = "claude-opus-5-6"


class Assistant:
    def __init__(self, store, embedder, client, k=3):
        self.store, self.embedder, self.client, self.k = store, embedder, client, k

    def ask(self, question):
        hits = self.store.search(self.embedder.query(question), self.k)
        response = self.client.messages.create(
            model=MODEL,
            max_tokens=500,
            system=SYSTEM,
            messages=[{"role": "user", "content": build_user(question, hits)}],
        )
        text = "".join(block.text for block in response.content if block.type == "text")
        return text, cited_sources(text, hits)
