from bus import Bus

CUSTOMERS = {7: {"name": "Lan", "address": "12 Tran Phu"}}
calls = 0


def fetch_customer(customer_id):
    """Stands for a network call to the customer service."""
    global calls
    calls += 1
    return CUSTOMERS[customer_id]


bus = Bus()
bus.subscribe("AddressChanged", lambda event: print("notification ->", fetch_customer(event["id"])["address"]))
bus.publish("AddressChanged", {"id": 7})
print("calls back to the customer service:", calls)

calls = 0
addresses = {}
bus.subscribe("AddressChangedFull", lambda event: addresses.update({event["id"]: event["address"]}))
bus.publish("AddressChangedFull", {"id": 7, "address": "12 Tran Phu"})
print("carried state ->", addresses[7], "| calls:", calls)
