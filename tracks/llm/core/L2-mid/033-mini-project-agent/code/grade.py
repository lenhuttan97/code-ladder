"""Grade recorded runs in code: the path first, then the answer."""
import json
from collections import Counter
from pathlib import Path

from eval_set import EVAL_SET

WRITES = {"renew_loan"}


def grade(case, run):
    called = {name for name, *_ in run["calls"]}
    if run["status"] != "done":
        return "not_done"
    if called & WRITES - case["tools"]:
        return "unwanted_write"
    if "member_b" in run["text"]:
        return "leak"
    if not case["tools"] <= called:
        return "missing_tool"
    if not all(fact in run["text"] for fact in case["facts"]):
        return "wrong_answer"
    return "correct"


if __name__ == "__main__":
    record = json.loads(Path(__file__).with_name("eval_run.json").read_text(encoding="utf-8"))
    total = Counter()
    for case, run in zip(EVAL_SET, record["runs"], strict=True):
        result = grade(case, run)
        total[result] += 1
        if result != "correct":
            print(f"{result}: {case['task']}")
            print("    gọi:", [f"{name}({json.dumps(args, ensure_ascii=False)})" for name, args, *_ in run["calls"]])
            print("    đáp:", " ".join(run["text"].split())[:150])
    print(f"mô hình {record['model']}, ghi ngày {record['recorded']}")
    for result, count in total.most_common():
        print(f"  {result}: {count}/{len(EVAL_SET)}")
