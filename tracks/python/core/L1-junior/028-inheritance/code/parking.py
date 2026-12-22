class Vehicle:
    hourly_rate = 5000

    def __init__(self, plate):
        self.plate = plate

    def fee(self, hours):
        return self.hourly_rate * hours

    def label(self):
        return f"Xe {self.plate}"


class Motorbike(Vehicle):
    pass


class Car(Vehicle):
    hourly_rate = 20000

    def __init__(self, plate, seats):
        super().__init__(plate)
        self.seats = seats

    def fee(self, hours):
        base = super().fee(hours)
        if self.seats > 7:
            return base + 10000
        return base


vehicles = [Motorbike("59A-111"), Car("51G-222", 5), Car("50B-333", 16)]
total = 0
for vehicle in vehicles:
    fee = vehicle.fee(3)
    total = total + fee
    print(vehicle.label(), fee)
print("Tổng:", total)
