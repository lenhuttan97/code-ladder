# module used by demo.py and the tests
"""Write a repeatable fake log."""
import random


def write_log(path, count, seed=1):
    rng = random.Random(seed)
    paths = ["/", "/cart", "/api/orders", "/api/pay"]
    with open(path, "w", encoding="utf-8") as file:
        for i in range(count):
            if i % 1000 == 999:
                file.write("### server restarted ###\n")
                continue
            hour = rng.choices([9, 14, 20], weights=[1, 2, 5])[0]
            status = rng.choices([200, 404, 500], weights=[90, 7, 3])[0]
            file.write(
                f"2026-03-01T{hour:02d}:{i % 60:02d}:00 GET {rng.choice(paths)} {status} {rng.randint(1, 900)}ms\n"
            )
