public class Main {
    public static void main(String[] args) {
        Animal pet = new Dog();
        System.out.println(pet.kind);
        System.out.println(pet.getKind());
    }
}

class Animal {
    String kind = "động vật";

    String getKind() {
        return kind;
    }
}

class Dog extends Animal {
    String kind = "chó";

    @Override
    String getKind() {
        return kind;
    }
}
