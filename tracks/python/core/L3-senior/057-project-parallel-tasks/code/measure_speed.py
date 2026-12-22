import os
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

from resize_folder import resize_folder
from sample_images import make_samples

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        make_samples(folder, count=24, size=500)
        print(f"24 images, {os.process_cpu_count()} logical CPUs")
        base = None
        for pool_class, workers in ((ProcessPoolExecutor, 1), (ThreadPoolExecutor, 4), (ProcessPoolExecutor, 2),
                                    (ProcessPoolExecutor, 4), (ProcessPoolExecutor, 8)):
            with pool_class(workers) as pool:
                start = time.perf_counter()
                resize_folder(folder, folder + "/small", pool)
                seconds = time.perf_counter() - start
            base = base or seconds
            print(f"{pool_class.__name__:<20} {workers} workers  {seconds:.2f}s  x{base / seconds:.1f}")
