public class Main {
    public static void main(String[] args) {
        Pet cat = new Pet();
        System.out.println(cat.name);
    }
}

class Pet {
    String name;

    Pet(String name) {
        this.name = name;
    }
}
