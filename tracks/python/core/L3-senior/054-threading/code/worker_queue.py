import queue
import threading


def run_workers(jobs, work, worker_count=3):
    """Run work(job) for every job. Return (results, errors), each as {job: value}."""
    waiting = queue.Queue()
    results, errors = {}, {}

    def worker():
        while True:
            try:
                job = waiting.get()
            except queue.ShutDown:
                return
            try:
                results[job] = work(job)
            except Exception as error:
                errors[job] = error

    threads = [threading.Thread(target=worker) for _ in range(worker_count)]
    for thread in threads:
        thread.start()
    for job in jobs:
        waiting.put(job)
    waiting.shutdown()
    for thread in threads:
        thread.join()
    return results, errors


if __name__ == "__main__":
    results, errors = run_workers(["4", "9", "x"], int)
    print(sorted(results.items()))
    print(errors)
