import anthropic
import psycopg

from ask import ask_folder
from embedders import RecordedEmbedder
from fake_claude import FakeClaude

QUESTIONS = ["Trả trễ bị phạt bao nhiêu?", "Wifi thư viện mật khẩu là gì?"]
REPLIES = ["Mỗi cuốn trả muộn bị tính 2.000 đồng một ngày [1].", "Không đủ thông tin trong tài liệu."]

with psycopg.connect(autocommit=True) as conn, FakeClaude(REPLIES) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    for question in QUESTIONS:
        text, sources = ask_folder("docs", question, conn, RecordedEmbedder(), client, table="demo")
        print("Hỏi:", question)
        print("Đáp:", text)
        print("Nguồn:", sources)
