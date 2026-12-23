from choose import MODELS

cheapest = min(MODELS, key=lambda m: m["output"])
print("Chỉ nhìn giá:", cheapest["id"])

# Hai con số giả định cho một mô hình rẻ bất kỳ, không phải số đo của mô hình nào ở trên.
wrong_rate, minutes, calls = 0.20, 3, 1000
hours = calls * wrong_rate * minutes / 60
print(f"Giả sử một mô hình rẻ sai {wrong_rate:.0%} của {calls} lượt, mỗi lượt sai sửa tay {minutes} phút: {hours:.0f} giờ")
