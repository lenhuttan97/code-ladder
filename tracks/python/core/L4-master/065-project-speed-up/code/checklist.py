import tempfile
from pathlib import Path

import fast_pipeline
import slow_pipeline
from sales_data import write_sales

with tempfile.TemporaryDirectory() as folder:
    source = Path(folder) / "sales.csv"
    write_sales(source, 1_000)
    slow = slow_pipeline.load(source, Path(folder) / "slow.db")
    fast = fast_pipeline.load(source, Path(folder) / "fast.db")
print("rows loaded, rejected:", slow, "same:", slow == fast)
