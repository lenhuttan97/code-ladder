class Vehicle:
    def fee(self, hours):
        return 5000 * hours


class Truck(Vehicle):
    def fee(self, hours, weight):
        return 5000 * hours + 1000 * weight


for vehicle in [Vehicle(), Truck()]:
    print(vehicle.fee(2))
