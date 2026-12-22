from mvcc import Store, WriteConflict

store = Store()
setup = store.begin()
setup.write("stock", 10)
setup.commit()

a, b = store.begin(), store.begin()
a.write("stock", a.read("stock") - 1)
a.commit()
try:
    b.write("stock", b.read("stock") - 1)
except WriteConflict as error:
    print("WriteConflict:", error)
