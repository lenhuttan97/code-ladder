import anthropic

from cost import cost
from fake_claude import FakeClaude, message, text

MODEL = "claude-sonnet-5-6"
messages = [{"role": "user", "content": "Tóm tắt giúp mình chính sách đổi trả."}]

reply = message(text("Đổi trả trong 7 ngày."), usage={"input_tokens": 1200, "output_tokens": 350})
with FakeClaude([reply]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    estimate = client.messages.count_tokens(model=MODEL, messages=messages)
    response = client.messages.create(model=MODEL, max_tokens=500, messages=messages)

print("count_tokens trước khi gửi (server giả ước lượng):", estimate.input_tokens)
used = response.usage
print("usage sau khi gửi:", used.input_tokens, "vào,", used.output_tokens, "ra")
print(f"Chi phí: {cost(MODEL, used.input_tokens, used.output_tokens):.4f} USD")
