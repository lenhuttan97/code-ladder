arrivals = [50, 50, 50, 50]
capacity = 40

waiting = 0
for minute, new in enumerate(arrivals, start=1):
    waiting += new
    done = min(waiting, capacity)
    waiting -= done
    print(f"phút {minute}: thêm {new}, làm {done}, còn chờ {waiting}")
