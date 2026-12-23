budget, spent = 0.010, 0.0
for turn in (1, 2, 3):
    if spent > budget:  # chỉ kiểm tra số đã tiêu
        print("dừng ở lượt", turn)
        break
    spent += 0.0075
    print(f"lượt {turn}: đã tiêu {spent:.4f} / {budget:.3f} USD")
