"""Run the agent on a real local model through Ollama's Anthropic-compatible API and save every run.

Needs Ollama on this host; run.sh does not call it.
docker run --rm --network host -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 \
    -v "$PWD:/w" -w /w ladder-llmapi python record_eval.py
"""
import asyncio
import datetime
import json
import sys

import anthropic
from mcp import Client, StdioServerParameters

from agent import run_agent
from eval_set import EVAL_SET

MODEL = "llama3.1:8b"


def estimate(**request):
    """Ollama has no token counting endpoint: 4 characters are roughly one token."""
    return len(json.dumps(request, ensure_ascii=False, default=str)) // 4


async def main():
    model_client = anthropic.Anthropic(base_url="http://localhost:11434", api_key="ollama", timeout=900)
    record = {"recorded": datetime.date.today().isoformat(), "model": MODEL, "runs": []}
    for case in EVAL_SET:
        server = StdioServerParameters(command=sys.executable, args=["loans_server.py"])
        async with Client(server) as mcp_client:  # a fresh server per task: renewals do not leak between tasks
            run = await run_agent(
                model_client, mcp_client, case["task"], "code_ladder",
                approve=lambda name, tool_input: True, budget=1.0, model=MODEL, count=estimate,
            )
        record["runs"].append({"task": case["task"], **run._asdict()})
        print(case["task"], run.status, [c[0] for c in run.calls], flush=True)
    with open("eval_run.json", "w", encoding="utf-8") as file:
        json.dump(record, file, ensure_ascii=False, indent=1)


asyncio.run(main())
