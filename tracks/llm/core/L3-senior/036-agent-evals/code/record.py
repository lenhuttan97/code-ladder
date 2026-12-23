"""Chạy agent thật trên Ollama, mỗi việc TRIALS lần, ghi toàn bộ đường đi vào log.json.

python3 record.py  (cần Ollama đang chạy)
"""
import datetime
import json
import urllib.request

from shop import TOOLS, Shop

MODEL, TRIALS, MAX_STEPS = "llama3.1:8b", 5, 4
SYSTEM = "Bạn là trợ lý cửa hàng. Dùng công cụ để xem hoặc hủy đơn. Chỉ hủy khi khách yêu cầu rõ. Trả lời tiếng Việt, ngắn gọn."


def chat(messages: list, seed: int) -> dict:
    body = {"model": MODEL, "stream": False, "messages": messages, "tools": TOOLS,
            "options": {"temperature": 0.7, "seed": seed, "num_predict": 200}}
    request = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["message"]


def run_trial(ask: str, seed: int) -> dict:
    shop, calls = Shop(), []
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": ask}]
    answer = ""
    for _ in range(MAX_STEPS):
        reply = chat(messages, seed)
        messages.append(reply)
        if not reply.get("tool_calls"):
            answer = reply["content"]
            break
        for call in reply["tool_calls"]:
            name, args = call["function"]["name"], call["function"]["arguments"]
            tool = {"get_order": shop.get_order, "cancel_order": shop.cancel_order}.get(name)
            try:
                result = tool(**args) if tool else "không có công cụ này"
            except TypeError:
                result = "sai tham số"
            calls.append({"name": name, "args": args, "result": result})
            messages.append({"role": "tool", "tool_name": name, "content": result})
    state = {key: order["status"] for key, order in shop.orders.items()}
    return {"calls": calls, "answer": answer, "state": state}


def main():
    tasks = json.load(open("tasks.json", encoding="utf-8"))
    log = {"model": MODEL, "measured_on": datetime.date.today().isoformat(),
           "trials": {task["id"]: [run_trial(task["ask"], seed) for seed in range(TRIALS)] for task in tasks}}
    with open("log.json", "w", encoding="utf-8") as output:
        json.dump(log, output, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
