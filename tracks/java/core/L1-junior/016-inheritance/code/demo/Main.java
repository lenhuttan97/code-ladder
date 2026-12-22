public class Main {
    public static void main(String[] args) {
        Vehicle bike = new Vehicle("59A-111", 5_000);
        Truck truck = new Truck("51C-222", 8);

        System.out.println(bike.getPlate() + ": " + bike.fee(3));
        System.out.println(truck.getPlate() + ": " + truck.fee(3));
        System.out.println("Cần cân xe: " + truck.needsWeighing());
    }
}
