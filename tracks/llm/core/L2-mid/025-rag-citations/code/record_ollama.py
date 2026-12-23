"""Ask a real local model every question, twice, and save the answers (needs Ollama; run.sh does not call it)."""
import datetime
import json
import urllib.request

from prompt import PLAIN_SYSTEM, SYSTEM, build_user
from questions import ANSWERABLE, UNANSWERABLE
from retrieve import search

MODEL = "llama3.1:8b"


def chat(system, user):
    body = {
        "model": MODEL,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "stream": False,
        "options": {"temperature": 0, "seed": 1},
    }
    request = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=900) as response:
        return json.load(response)["message"]["content"]


questions = [q for q, _ in ANSWERABLE] + UNANSWERABLE
run = {"recorded": datetime.date.today().isoformat(), "model": MODEL, "answers": {}}
for name, system in [("plain", PLAIN_SYSTEM), ("grounded", SYSTEM)]:
    run["answers"][name] = {}
    for question in questions:
        run["answers"][name][question] = chat(system, build_user(question, search(question)))
        print(name, question, flush=True)
with open("ollama_run.json", "w", encoding="utf-8") as file:
    json.dump(run, file, ensure_ascii=False, indent=1)
