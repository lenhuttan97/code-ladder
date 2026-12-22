import cProfile
import pstats
import tempfile
from pathlib import Path

import slow_pipeline
from sales_data import write_sales

with tempfile.TemporaryDirectory() as folder:
    source = Path(folder) / "sales.csv"
    write_sales(source, 5_000)
    with cProfile.Profile() as profile:
        slow_pipeline.load(source, Path(folder) / "slow.db")
pstats.Stats(profile).sort_stats("tottime").print_stats(6)
