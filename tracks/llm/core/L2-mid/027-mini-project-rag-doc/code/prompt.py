"""The grounded prompt and the check on what comes back (lesson 025)."""
import re

REFUSAL = "Không đủ thông tin trong tài liệu."

SYSTEM = f"""Bạn trả lời câu hỏi của thành viên thư viện dựa vào các tài liệu được đưa.
Mỗi câu trả lời phải kết thúc bằng số tài liệu làm nguồn trong ngoặc vuông, ví dụ [2].
Tài liệu dùng từ khác với câu hỏi vẫn tính là có thông tin.
Chỉ khi không tài liệu nào nói về điều được hỏi, hãy viết đúng câu: {REFUSAL}"""


def build_user(question, hits):
    documents = "\n".join(
        f'<document id="{i}" source="{source}">\n{content}\n</document>'
        for i, (source, content) in enumerate(hits, 1)
    )
    return f"<documents>\n{documents}\n</documents>\n\nCâu hỏi: {question}"


def cited_sources(answer, hits):
    """Sources the answer cites; [] for a refusal. ValueError when it cannot be trusted."""
    if answer.strip() == REFUSAL:
        return []
    ids = sorted({int(n) for n in re.findall(r"\[(\d+)\]", answer)})
    if not ids or not all(1 <= i <= len(hits) for i in ids):
        raise ValueError(f"answer has no usable citation: {answer!r}")
    return [hits[i - 1][0] for i in ids]
