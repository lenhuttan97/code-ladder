# module: code that depends on time and environment
import os
import time


def greeting():
    name = os.environ.get("USER_NAME", "bạn")
    hour = time.localtime().tm_hour
    return f"Chào buổi {'sáng' if hour < 12 else 'chiều'}, {name}"


def warn_if_low(stock):
    if stock < 3:
        print("sắp hết hàng")
