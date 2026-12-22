from mvcc import Store

store = Store()
first = store.begin()
first.write("stock", 0)
first.commit()

forgotten = store.begin()
for amount in range(1, 1001):
    update = store.begin()
    update.write("stock", amount)
    update.commit()

print("versions:", len(store.rows["stock"]))
print("vacuum removes:", store.vacuum())
forgotten.commit()
print("vacuum after the old reader ends:", store.vacuum())
print("versions:", len(store.rows["stock"]))
