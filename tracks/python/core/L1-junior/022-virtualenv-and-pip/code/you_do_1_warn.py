import sys

if sys.prefix != sys.base_prefix:
    print("Đã sẵn sàng")
else:
    print("Hãy kích hoạt .venv trước")
