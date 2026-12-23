from client import ASK, client_for
from fake_claude import FakeClaude

with FakeClaude(["Ánh sáng xanh bị không khí tán xạ nhiều hơn."]) as fake:
    with client_for(fake).messages.stream(**ASK) as stream:
        for number, chunk in enumerate(stream.text_stream, 1):
            print(f"mẩu {number}: {chunk!r}")
        final = stream.get_final_message()

print("stop_reason:", final.stop_reason)
print("output_tokens:", final.usage.output_tokens)
print("stream trong request:", fake.requests[0]["body"]["stream"])
