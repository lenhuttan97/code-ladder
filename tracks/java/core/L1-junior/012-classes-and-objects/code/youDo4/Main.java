public class Main {
    public static void main(String[] args) {
        String[] names = {"Mun", "Vàng", "Bông"};
        double[] weights = {6.5, 12, 3};
        Pet[] pets = new Pet[3];
        for (int i = 0; i < pets.length; i++) {
            pets[i] = new Pet();
            pets[i].name = names[i];
            pets[i].weight = weights[i];
        }

        Pet heaviest = pets[0];
        for (Pet pet : pets) {
            if (pet.weight > heaviest.weight) {
                heaviest = pet;
            }
        }
        System.out.println(heaviest.name);
    }
}
