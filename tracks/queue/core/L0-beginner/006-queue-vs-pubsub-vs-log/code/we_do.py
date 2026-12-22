from channels import Log

log = Log()
for sale in [30, 25, 40]:
    log.append(sale)

print("tổng lần đầu", sum(log.read("thống kê")))
log.append(10)
print("phần mới", log.read("thống kê"))
log.positions["thống kê"] = 0
print("tính lại từ đầu", sum(log.read("thống kê")))
