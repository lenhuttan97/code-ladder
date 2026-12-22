import queue
import threading
import time

jobs = queue.Queue()


def worker():
    while True:
        order = jobs.get()
        time.sleep(0.2)
        jobs.task_done()


threading.Thread(target=worker, daemon=True).start()

start = time.perf_counter()
for order in ["trà", "cà phê", "nước cam"]:
    jobs.put(order)
print(f"nhận đơn hết {time.perf_counter() - start:.1f} giây")
jobs.join()
print(f"pha hết {time.perf_counter() - start:.1f} giây")
