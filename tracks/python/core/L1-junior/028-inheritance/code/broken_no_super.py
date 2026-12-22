class Vehicle:
    def __init__(self, plate):
        self.plate = plate


class Car(Vehicle):
    def __init__(self, plate, seats):
        self.seats = seats


print(Car("51G-222", 5).plate)
