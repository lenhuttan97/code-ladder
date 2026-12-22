import queue
import threading
import time

requests = queue.Queue()
reports = {}


def worker():
    report_id = requests.get()
    time.sleep(0.3)
    reports[report_id] = "120 đơn"


threading.Thread(target=worker, daemon=True).start()
requests.put("r-1")
print(reports["r-1"])
