# module: a made-up sales file, the same on every run. Every 500th line is broken.
import csv
import random


def write_sales(path, count, seed=1):
    rng = random.Random(seed)
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["sold_at", "shop", "product", "amount"])
        for number in range(count):
            amount = "oops" if number % 500 == 499 else rng.randrange(1, 500)
            writer.writerow([f"2026-{rng.randrange(1, 13):02d}-{rng.randrange(1, 29):02d} 10:00:00",
                             f"shop-{rng.randrange(20)}", f"product-{rng.randrange(300)}", amount])
