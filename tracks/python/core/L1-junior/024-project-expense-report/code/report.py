import json
import sys

from expenses import load_expenses, total_by_month


def main(source, target):
    expenses, problems = load_expenses(source)
    report = {"months": total_by_month(expenses), "skipped": len(problems)}
    with open(target, "w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2)
    for problem in problems:
        print("Bỏ qua", problem)
    print(f"Đã ghi {len(expenses)} khoản vào {target}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Cách dùng: report.py <file.csv> <file.json>")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
