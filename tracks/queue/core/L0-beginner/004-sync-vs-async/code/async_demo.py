import queue
import threading
import time
from tasks import make_avatar, send_email

jobs = queue.Queue()


def worker():
    while True:
        task, user = jobs.get()
        task(user)
        print(f"  worker xong {task.__name__}")
        jobs.task_done()


def register(user):
    jobs.put((send_email, user))
    jobs.put((make_avatar, user))
    return "đăng ký xong"


threading.Thread(target=worker, daemon=True).start()

start = time.perf_counter()
print(register("An"))
print(f"An chờ {time.perf_counter() - start:.1f} giây")
jobs.join()
print(f"mọi việc xong sau {time.perf_counter() - start:.1f} giây")
