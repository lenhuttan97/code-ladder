"""Chạy bộ ca trên mô hình thật qua API tương thích Anthropic của Ollama. Ghi eval_log.json.

python3 record.py  (cần Ollama ở cổng 11434)
"""
import datetime
import json

from evals import load_cases, run_case

MODEL, TRIALS = "llama3.1:8b", 3


def main():
    log = {"model": MODEL, "measured_on": datetime.date.today().isoformat(),
           "runs": {case["id"]: [run_case(case, "http://127.0.0.1:11434", MODEL) for _ in range(TRIALS)]
                    for case in load_cases()}}
    with open("eval_log.json", "w", encoding="utf-8") as output:
        json.dump(log, output, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
