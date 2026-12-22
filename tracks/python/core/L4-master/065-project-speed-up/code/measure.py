import tempfile
import time
from pathlib import Path

import fast_pipeline
import slow_pipeline
from sales_data import write_sales

ROWS = 5_000

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "sales.csv"
        write_sales(source, ROWS)
        for name, load in (("slow", slow_pipeline.load), ("fast", fast_pipeline.load)):
            start = time.perf_counter()
            result = load(source, Path(folder) / f"{name}.db")
            print(f"{name}: {result} in {time.perf_counter() - start:.2f} s")
