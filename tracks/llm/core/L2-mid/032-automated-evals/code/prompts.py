"""Three grader prompts. Each ends in a one-word verdict so the code can read the verdict."""

VAGUE = "Chấm xem câu trả lời có tốt không. Chỉ viết một từ: pass hoặc fail."

RUBRIC = """Bạn chấm câu trả lời của nhân viên thư viện so với đáp án chuẩn.
pass: đủ mọi ý của đáp án chuẩn (con số, điều kiện, đơn vị), dùng từ khác vẫn được.
fail: thiếu một điều kiện hoặc con số, sai, hoặc thêm thông tin không có trong đáp án chuẩn.
Lịch sự hay dài dòng không làm câu trả lời đúng hơn.
Chỉ viết một từ: pass hoặc fail."""

STEPS = """Bạn chấm câu trả lời của nhân viên thư viện so với đáp án chuẩn. Làm theo ba bước, viết ngắn:
1. Liệt kê từng ý của đáp án chuẩn và ghi câu trả lời có ý đó không. Dùng từ khác hoặc viết số bằng chữ vẫn là có.
2. Liệt kê thông tin trong câu trả lời mà đáp án chuẩn không có hoặc nói ngược lại.
3. Dòng cuối cùng viết đúng một trong hai: VERDICT: pass hoặc VERDICT: fail.
pass chỉ khi không thiếu ý nào ở bước 1 và bước 2 trống."""


def user_message(question, reference, answer):
    return f"<question>{question}</question>\n<reference>{reference}</reference>\n<answer>{answer}</answer>"
