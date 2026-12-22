import time
from tasks import make_avatar, send_email


def register(user):
    send_email(user)
    make_avatar(user)
    return "đăng ký xong"


start = time.perf_counter()
print(register("An"))
print(f"An chờ {time.perf_counter() - start:.1f} giây")
