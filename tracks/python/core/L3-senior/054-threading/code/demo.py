import threading
import time


def download(name, seconds, results):
    time.sleep(seconds)
    results[name] = f"{name} done"


results = {}
start = time.perf_counter()
threads = [threading.Thread(target=download, args=(f"file{i}", 0.2, results)) for i in range(5)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
elapsed = time.perf_counter() - start

print(sorted(results))
print("faster than one by one:", elapsed < 0.6)
