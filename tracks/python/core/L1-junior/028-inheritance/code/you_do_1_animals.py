class Animal:
    def sound(self):
        return "..."


class Dog(Animal):
    def sound(self):
        return "gâu"


class Cat(Animal):
    def sound(self):
        return "meo"


class Fish(Animal):
    pass


for animal in [Dog(), Cat(), Fish()]:
    print(animal.sound())
