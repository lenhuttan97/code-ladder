public class Main {
    public static void main(String[] args) {
        Animal pet = new Dog();
        pet.fetch();
    }
}

class Animal {
}

class Dog extends Animal {
    void fetch() {
        System.out.println("nhặt bóng");
    }
}
