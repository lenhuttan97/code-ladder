from cachesim import CacheSim

block = {"type": "text", "text": "Trả lời ngắn gọn. " * 20, "cache_control": {"type": "ephemeral"}}
body = {"model": "claude-sonnet-5-6", "system": [block], "messages": [{"role": "user", "content": "a"}]}
sim = CacheSim()
for turn in (1, 2):
    usage = sim(body)["usage"]
    print(f"lượt {turn}: ghi {usage['cache_creation_input_tokens']}, đọc {usage['cache_read_input_tokens']}")
