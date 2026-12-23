import anthropic

from fake_claude import FakeClaude
from rag import answer

with FakeClaude(["Phụ kiện như cáp và củ sạc được bảo hành 6 tháng [1].",
                 "Không đủ thông tin trong tài liệu."]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    for question in ["Củ sạc được bảo hành bao lâu?", "Số điện thoại tổng đài là bao nhiêu?"]:
        text, sources = answer(client, question)
        print("Hỏi:", question)
        print("Đáp:", text)
        print("Nguồn:", sources)
    sent = fake.requests[0]["body"]["messages"][0]["content"]

print("--- prompt của câu đầu (đoạn đầu tiên) ---")
print(sent.split("</document>")[0])
