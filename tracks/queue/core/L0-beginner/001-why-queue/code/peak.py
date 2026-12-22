arrivals = [20, 20, 80, 60, 20, 10, 10]  # đơn mới mỗi phút
capacity = 40                            # số đơn bếp làm được mỗi phút

waiting = 0
for minute, new in enumerate(arrivals, start=1):
    waiting += new
    done = min(waiting, capacity)
    waiting -= done
    print(f"phút {minute}: thêm {new}, làm {done}, còn chờ {waiting}")
