public class Main {
    public static void main(String[] args) {
        System.out.println(new Pet("Mun").name);
    }
}

class Pet {
    String name;

    Pet(String name) {
        name = name;
    }
}
