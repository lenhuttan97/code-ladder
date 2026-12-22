public class Main {
    public static void main(String[] args) {
        Delivery[] deliveries = {
            new Delivery("Huế"),
            new ExpressDelivery("Vinh"),
            new PickupDelivery()
        };

        int total = 0;
        for (Delivery delivery : deliveries) {
            int fee = delivery.fee(4);
            total += fee;
            System.out.println(delivery + ": " + fee);
        }
        System.out.println("Tổng: " + total);
    }
}
