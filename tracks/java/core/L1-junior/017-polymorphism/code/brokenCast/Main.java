public class Main {
    public static void main(String[] args) {
        Animal pet = new Cat();
        Dog dog = (Dog) pet;
        System.out.println(dog);
    }
}

class Animal {
}

class Dog extends Animal {
}

class Cat extends Animal {
}
