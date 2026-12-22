from collections import Counter

truth = ["other"] * 95 + ["refund"] * 5
lazy = ["other"] * 100

accuracy = sum(a == b for a, b in zip(truth, lazy)) / 100
found = sum(a == b == "refund" for a, b in zip(truth, lazy))
print(f"accuracy {accuracy:.0%}, refunds found {found} of {Counter(truth)['refund']}")
