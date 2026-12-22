import cProfile
import pstats

from slow_report import build_report, load_orders

orders = load_orders()
with cProfile.Profile() as profile:
    build_report(orders)

stats = pstats.Stats(profile)
rows = [(name, calls, total, cumulative) for (_, _, name), (_, calls, total, cumulative, _) in stats.stats.items()]
whole = max(cumulative for *_, cumulative in rows)
print(f"{'function':<28}{'calls':>8}{'own %':>8}{'with callees %':>16}")
for name, calls, total, cumulative in sorted(rows, key=lambda row: -row[3])[:6]:
    print(f"{name:<28}{calls:>8}{100 * total / whole:>8.0f}{100 * cumulative / whole:>16.0f}")
