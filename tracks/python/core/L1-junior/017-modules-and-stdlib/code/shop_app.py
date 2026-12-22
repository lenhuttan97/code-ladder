import pricing
from pricing import boxes_needed

total = pricing.add_tax(250000)
print("Phải trả:", total)
print("Số hộp:", boxes_needed(20, 6))
print("Thuế:", pricing.TAX_PERCENT, "%")
