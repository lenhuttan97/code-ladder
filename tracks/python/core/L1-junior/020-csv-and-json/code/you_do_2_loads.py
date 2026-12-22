import json

order = json.loads('{"items": [{"qty": 2}, {"qty": 5}]}')
total = 0
for item in order["items"]:
    total = total + item["qty"]
print(total)
