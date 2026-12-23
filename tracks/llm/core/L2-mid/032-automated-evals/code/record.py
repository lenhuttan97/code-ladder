"""Run both grader prompts on a real local model and save the replies (needs Ollama; run.sh does not call it)."""
import datetime
import json
import urllib.request

from cases import CASES
from prompts import RUBRIC, STEPS, VAGUE, user_message

MODEL = "llama3.1:8b"


def chat(system, user):
    body = {
        "model": MODEL,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "stream": False,
        "options": {"temperature": 0, "seed": 1, "num_predict": 300},
    }
    request = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=900) as response:
        return json.load(response)["message"]["content"]


run = {"recorded": datetime.date.today().isoformat(), "model": MODEL, "replies": {}}
for name, system in [("vague", VAGUE), ("rubric", RUBRIC), ("steps", STEPS)]:
    run["replies"][name] = [chat(system, user_message(q, ref, ans)) for q, ref, ans, _ in CASES]
    print(name, flush=True)
with open("grader_run.json", "w", encoding="utf-8") as file:
    json.dump(run, file, ensure_ascii=False, indent=1)
