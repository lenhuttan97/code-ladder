from retry import TemporaryError, send_email

now = 0
for attempt in range(1, 6):
    try:
        send_email("lan@example.com", now)
    except TemporaryError:
        continue
print(f"Thử {attempt} lần, vẫn ở giây {now}, email chưa gửi")
