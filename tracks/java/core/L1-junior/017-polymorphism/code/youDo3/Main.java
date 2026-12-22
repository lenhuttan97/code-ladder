public class Main {
    public static void main(String[] args) {
        Delivery[] deliveries = {new Delivery("Huế"), new ExpressDelivery("Vinh"), new PickupDelivery()};
        int count = 0;
        for (Delivery delivery : deliveries) {
            if (delivery instanceof ExpressDelivery) {
                count++;
            }
        }
        System.out.println(count);
    }
}
