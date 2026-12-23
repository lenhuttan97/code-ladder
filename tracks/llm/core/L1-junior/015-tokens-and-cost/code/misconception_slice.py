history = [
    {"role": "user", "content": "Mình dị ứng đậu phộng."},
    {"role": "assistant", "content": "Mình đã ghi nhớ."},
    {"role": "user", "content": "Hôm nay trời nóng nhỉ."},
    {"role": "assistant", "content": "Nóng thật."},
    {"role": "user", "content": "Gợi ý cho mình một món tráng miệng."},
]

sent = history[-3:]  # "giữ 3 tin gần nhất cho rẻ"
for message in sent:
    print(f"{message['role']}: {message['content']}")
