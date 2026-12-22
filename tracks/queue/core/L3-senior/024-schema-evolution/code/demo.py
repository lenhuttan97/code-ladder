from versions import read_v1, read_v2

old_message = {"id": 1, "total": 50000}
new_message = {"id": 2, "total": 20, "currency": "USD"}

for reader in (read_v1, read_v2):
    for message in (old_message, new_message):
        print(reader.__name__, "->", reader(message))
