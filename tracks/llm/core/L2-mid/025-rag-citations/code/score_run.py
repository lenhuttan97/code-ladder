"""Score the recorded answers of a real local model."""
import json
from pathlib import Path

from prompt import REFUSAL, cited_ids
from questions import ANSWERABLE, UNANSWERABLE

run = json.loads(Path(__file__).with_name("ollama_run.json").read_text(encoding="utf-8"))


def refused(answer):
    return answer.strip() == REFUSAL


print(f"mô hình {run['model']}, ghi ngày {run['recorded']}")
for name, answers in run["answers"].items():
    correct = sum(fact in answers[q] for q, fact in ANSWERABLE)
    wrongly_refused = sum(refused(answers[q]) for q, _ in ANSWERABLE)
    cited = sum(bool(cited_ids(answers[q])) for q, _ in ANSWERABLE)
    print(f"[{name}]")
    print(f"  có đáp án trong tài liệu: đúng {correct}/{len(ANSWERABLE)}, từ chối nhầm {wrongly_refused}, có trích số {cited}")
    print(f"  không có đáp án: từ chối đúng câu mẫu {sum(refused(answers[q]) for q in UNANSWERABLE)}/{len(UNANSWERABLE)}")
