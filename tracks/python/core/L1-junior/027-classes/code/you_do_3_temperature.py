class Thermostat:
    def __init__(self, target):
        self.target = target

    def change(self, delta):
        new_target = self.target + delta
        if new_target < 16 or new_target > 30:
            raise ValueError("nhiệt độ phải từ 16 đến 30")
        self.target = new_target


room = Thermostat(28)
room.change(1)
print(room.target)
try:
    room.change(5)
except ValueError as error:
    print("Lỗi:", error)
print(room.target)
