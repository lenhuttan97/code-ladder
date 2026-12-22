class InvalidUsernameError(Exception):
    pass


def check_username(name):
    if len(name) < 3:
        raise InvalidUsernameError("quá ngắn")
    if " " in name:
        raise InvalidUsernameError("có dấu cách")


for name in ["an", "lan anh", "lananh"]:
    try:
        check_username(name)
    except InvalidUsernameError as error:
        print(f"{name}: {error}")
    else:
        print(f"{name}: hợp lệ")
