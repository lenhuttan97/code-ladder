import json

store = {}
store["order:101"] = json.dumps({"customer": "Lan", "items": {"Tea": 2, "Coffee": 1}})
store["order:102"] = json.dumps({"customer": "Minh", "items": {"Tea": 5}})
store["sold:Tea"] = 7
store["sold:Coffee"] = 1

print("Q1", json.loads(store["order:101"]))
print("Q2", {key.removeprefix("sold:"): store[key] for key in ("sold:Tea", "sold:Coffee")})
print("Q3 key that holds the product name: none, it is inside", store["order:101"])
