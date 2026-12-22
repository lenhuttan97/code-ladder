from channels import WorkQueue

events = WorkQueue()
events.send("đơn 1 đã trả tiền")
print("kho nhận", events.receive())
print("kế toán nhận", events.receive())
