def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"

    return greet


hello = make_greeter("Xin chào")
bye = make_greeter("Tạm biệt")
print(hello("Lan"))
print(bye("Lan"))
