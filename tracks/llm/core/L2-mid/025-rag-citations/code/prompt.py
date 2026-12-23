"""The grounded prompt and the check on what comes back."""
import re

REFUSAL = "Không đủ thông tin trong tài liệu."

SYSTEM = f"""Bạn trả lời câu hỏi của khách hàng, chỉ dựa vào các tài liệu được đưa.
Sau mỗi ý, ghi số tài liệu làm nguồn trong ngoặc vuông, ví dụ [2].
Nếu tài liệu không chứa câu trả lời, chỉ viết đúng câu: {REFUSAL}
Không dùng kiến thức ngoài tài liệu."""

PLAIN_SYSTEM = "Bạn trả lời câu hỏi của khách hàng dựa vào các tài liệu được đưa."


def build_user(question, hits):
    documents = "\n".join(
        f'<document id="{i}" source="{source}">\n{text}\n</document>'
        for i, (_, source, text) in enumerate(hits, 1)
    )
    return f"<documents>\n{documents}\n</documents>\n\nCâu hỏi: {question}"


def cited_ids(answer):
    return {int(n) for n in re.findall(r"\[(\d+)\]", answer)}


def check_answer(answer, hits):
    """The sources an answer cites; [] for a refusal. Raises ValueError when the answer cannot be trusted."""
    if answer.strip() == REFUSAL:
        return []
    ids = cited_ids(answer)
    if not ids:
        raise ValueError("answer cites no document")
    unknown = sorted(i for i in ids if not 1 <= i <= len(hits))
    if unknown:
        raise ValueError(f"answer cites documents that were not sent: {unknown}")
    return [hits[i - 1][1] for i in sorted(ids)]
