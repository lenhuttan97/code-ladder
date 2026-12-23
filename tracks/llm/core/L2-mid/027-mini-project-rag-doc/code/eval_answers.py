"""Grade the recorded answers of a real local model, in code."""
import json
from collections import Counter
from pathlib import Path

from chunks import load_chunks
from eval_set import EVAL_SET
from prompt import REFUSAL, cited_sources

run = json.loads(Path(__file__).with_name("answers.json").read_text(encoding="utf-8"))


def grade(answer, hits, source, fact):
    try:
        cited = cited_sources(answer, hits)
    except ValueError:
        return "bad_citation"
    if source is None:
        return "correct" if answer.strip() == REFUSAL else "fabricated"
    if answer.strip() == REFUSAL:
        return "false_refusal"
    return "correct" if fact in answer and source in cited else "wrong_answer"


if __name__ == "__main__":
    texts = dict(load_chunks(Path(__file__).with_name("docs")))
    total = Counter()
    for question, source, fact in EVAL_SET:
        record = run["answers"][question]
        hits = [(s, texts[s]) for s in record["sources"]]
        result = grade(record["text"], hits, source, fact)
        total[result] += 1
        if result != "correct":
            print(f"{result}: {question}\n    {record['text']}")
    print(f"mô hình {run['model']}, ghi ngày {run['recorded']}")
    for result, count in total.most_common():
        print(f"  {result}: {count}/{len(EVAL_SET)}")
