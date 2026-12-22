import java.util.Map;

public class AccessDemo {
    public static void main(String[] args) {
        Orders orders = new Orders(Map.of(
                1, new Orders.Order(1, "Lan", "12 Tran Phu, Hue"),
                2, new Orders.Order(2, "Minh", "5 Le Loi, Hue")));
        Orders.User lan = new Orders.User("Lan", false);
        System.out.println("unsafe, Lan opens /orders/2: " + orders.findUnsafe(2));
        System.out.println("safe, Lan opens /orders/2:   " + orders.find(lan, 2));
        System.out.println("safe, Lan opens /orders/99:  " + orders.find(lan, 99));
        System.out.println("safe, Lan opens /orders/1:   " + orders.find(lan, 1).isPresent());
    }
}
