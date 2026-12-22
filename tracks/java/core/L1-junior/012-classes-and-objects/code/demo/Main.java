public class Main {
    public static void main(String[] args) {
        Pet cat = new Pet();
        cat.name = "Mun";
        cat.age = 2;
        cat.weight = 6.5;

        Pet dog = new Pet();
        dog.name = "Vàng";
        dog.age = 4;
        dog.weight = 12;

        cat.birthday();
        System.out.println(cat.describe());
        System.out.println(dog.describe());
        System.out.println("Mun cần ăn kiêng: " + cat.needsDiet(5));
    }
}
