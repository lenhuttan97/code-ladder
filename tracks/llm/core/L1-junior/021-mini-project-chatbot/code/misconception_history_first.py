history = []


def ask(question, fail=False):
    history.append({"role": "user", "content": question})  # ghi trước khi gọi API
    if fail:
        raise ConnectionError("mất mạng")
    history.append({"role": "assistant", "content": "..."})


ask("Mấy giờ mở cửa?")
try:
    ask("Đổi hàng được không?", fail=True)
except ConnectionError:
    pass
ask("Đổi hàng được không?")
print([message["role"] for message in history])
