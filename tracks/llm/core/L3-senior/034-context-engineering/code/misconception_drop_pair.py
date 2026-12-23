from history import build_history

history = build_history()
trimmed = history[:1] + history[2:]  # bỏ tin assistant chứa tool_use đầu tiên cho gọn

asked = {b["id"] for m in trimmed if m["role"] == "assistant" for b in m["content"] if b["type"] == "tool_use"}
answered = {b["tool_use_id"] for m in trimmed[1:] if m["role"] == "user"
            for b in m["content"] if b["type"] == "tool_result"}
print("tool_result không còn tool_use:", sorted(answered - asked))
