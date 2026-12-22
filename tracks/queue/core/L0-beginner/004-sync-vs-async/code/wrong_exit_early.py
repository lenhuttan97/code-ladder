import queue
import threading
import time

jobs = queue.Queue()


def worker():
    while True:
        user = jobs.get()
        time.sleep(0.3)
        print("đã gửi thư cho", user)


threading.Thread(target=worker, daemon=True).start()
jobs.put("An")
print("đăng ký xong")
