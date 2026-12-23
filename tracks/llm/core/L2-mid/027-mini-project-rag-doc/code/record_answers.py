"""Answer the eval set with a real local model and save the answers into answers.json.

Needs Ollama on this host; run.sh does not call it. Uses the recorded vectors, so only Python is needed:
python3 record_answers.py
"""
import datetime
import json
import urllib.request

from chunks import load_chunks
from embedders import RecordedEmbedder
from eval_set import EVAL_SET
from prompt import SYSTEM, build_user

MODEL = "llama3.1:8b"


def chat(user):
    body = {
        "model": MODEL,
        "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}],
        "stream": False,
        "options": {"temperature": 0, "seed": 1},
    }
    request = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=900) as response:
        return json.load(response)["message"]["content"]


embedder = RecordedEmbedder()
chunks = load_chunks("docs")
vectors = embedder.passages([c.text for c in chunks])
run = {"recorded": datetime.date.today().isoformat(), "model": MODEL, "answers": {}}
for question, _, _ in EVAL_SET:
    query = embedder.query(question)
    scores = [sum(a * b for a, b in zip(query, v)) for v in vectors]
    top = sorted(range(len(chunks)), key=scores.__getitem__, reverse=True)[:3]
    hits = [(chunks[i].source, chunks[i].text) for i in top]
    run["answers"][question] = {"sources": [s for s, _ in hits], "text": chat(build_user(question, hits))}
    print(question, flush=True)
with open("answers.json", "w", encoding="utf-8") as file:
    json.dump(run, file, ensure_ascii=False, indent=1)
