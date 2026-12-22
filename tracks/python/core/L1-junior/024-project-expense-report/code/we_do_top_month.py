def top_month(totals):
    month_sums = []
    for month, categories in totals.items():
        month_sums.append((month, sum(categories.values())))
    return max(month_sums, key=lambda item: item[1])


totals = {
    "2026-01": {"ăn uống": 120000, "đi lại": 30000},
    "2026-02": {"nhà ở": 2000000},
}
month, amount = top_month(totals)
print(f"{month}: {amount}")
