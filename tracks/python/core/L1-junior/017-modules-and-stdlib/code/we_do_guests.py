from text_tools import clean_name

for guest in ["  lan   anh ", "MINH"]:
    print("Khách:", clean_name(guest))
print("Tên module:", __name__)
