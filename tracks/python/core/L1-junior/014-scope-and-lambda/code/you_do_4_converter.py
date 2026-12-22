def make_converter(factor, unit):
    def convert(value):
        return f"{value * factor} {unit}"

    return convert


km_to_m = make_converter(1000, "m")
hour_to_min = make_converter(60, "phút")
print(km_to_m(3))
print(hour_to_min(2))
