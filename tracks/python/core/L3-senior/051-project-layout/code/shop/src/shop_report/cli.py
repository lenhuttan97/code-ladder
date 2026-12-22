"""Entry point: read arguments and files, call the rules, print the result."""
import argparse
import csv

from shop_report.report import total_by_product


def main() -> None:
    parser = argparse.ArgumentParser(prog="shop-report")
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for product, total in sorted(total_by_product(rows).items()):
        print(f"{product}: {total}")
