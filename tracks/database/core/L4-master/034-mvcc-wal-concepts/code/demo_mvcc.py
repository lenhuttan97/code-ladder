from mvcc import Store

store = Store()
setup = store.begin()
setup.write("stock", 10)
setup.commit()

report = store.begin()
print("report reads", report.read("stock"))

sale = store.begin()
sale.write("stock", 9)
print("sale reads  ", sale.read("stock"))
print("report reads", report.read("stock"))
sale.commit()
print("report reads", report.read("stock"), "(sale has committed)")
print("new transaction reads", store.begin().read("stock"))

for version in store.rows["stock"]:
    print(version)
