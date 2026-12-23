from questions import ANSWERABLE, UNANSWERABLE
from retrieve import search

answerable = [search(q)[0][0] for q, _ in ANSWERABLE]
unanswerable = [search(q)[0][0] for q in UNANSWERABLE]
print(f"điểm cao nhất, câu CÓ đáp án:    {min(answerable):.3f} đến {max(answerable):.3f}")
print(f"điểm cao nhất, câu KHÔNG đáp án: {min(unanswerable):.3f} đến {max(unanswerable):.3f}")
