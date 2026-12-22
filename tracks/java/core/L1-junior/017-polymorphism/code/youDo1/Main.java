public class Main {
    public static void main(String[] args) {
        Animal[] animals = {new Dog(), new Cat(), new Fish()};
        for (Animal animal : animals) {
            System.out.println(animal.sound());
        }
    }
}

class Animal {
    String sound() {
        return "...";
    }
}

class Dog extends Animal {
    @Override
    String sound() {
        return "gâu";
    }
}

class Cat extends Animal {
    @Override
    String sound() {
        return "meo";
    }
}

class Fish extends Animal {
}
