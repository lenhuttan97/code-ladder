import queue
import threading
import time

requests = queue.Queue()
reports = {}


def worker():
    while True:
        report_id = requests.get()
        time.sleep(0.3)
        reports[report_id] = "120 đơn"
        requests.task_done()


threading.Thread(target=worker, daemon=True).start()

requests.put("r-1")
print("hỏi lần 1:", reports.get("r-1", "đang làm"))
requests.join()
print("hỏi lần 2:", reports.get("r-1", "đang làm"))
