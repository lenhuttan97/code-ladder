from blocks import media_type
from make_samples import receipt_png
from receipt import Receipt, problems

print("1. two mistakes that cancel out")
receipt = Receipt(shop="MINI MART", total=100000, items=[
    {"name": "BREAD", "quantity": 2, "amount": 35000},  # printed: 30000
    {"name": "MILK", "quantity": 1, "amount": 20000},  # printed: 25000
    {"name": "APPLE", "quantity": 3, "amount": 45000},
])
print("  problems found:", problems(receipt))

print("2. trusting the file name")
print("  receipt.jpg is really:", media_type(receipt_png()))

print("3. comparing the limit with the file size")
raw = 8_000_000
encoded = 4 * ((raw + 2) // 3)
print(f"  file {raw / 1e6:.1f} MB, base64 {encoded / 1e6:.1f} MB, over 10 MB: {encoded > 10_000_000}")
