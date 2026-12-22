arrivals = [20, 20, 80, 60, 20, 10, 10]
capacity = 40

lost = 0
for minute, new in enumerate(arrivals, start=1):
    done = min(new, capacity)
    lost += new - done
    print(f"phút {minute}: thêm {new}, làm {done}, từ chối {new - done}")
print(f"tổng cộng từ chối {lost} đơn")
