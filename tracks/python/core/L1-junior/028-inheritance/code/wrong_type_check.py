class Motorbike:
    pass


class Car:
    pass


class Bus:
    pass


def fee(vehicle):
    if isinstance(vehicle, Car):
        return 20000
    return 5000


print(fee(Bus()))
