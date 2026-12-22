import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class Demo {
    record Order(String customer, int total, boolean paid) {}

    static final List<Order> ORDERS = List.of(
            new Order("Lan", 120, true), new Order("Minh", 80, false),
            new Order("Hoa", 200, true), new Order("Lan", 45, true));

    public static void main(String[] args) {
        List<Order> kept = new ArrayList<>();
        for (Order order : ORDERS) {
            if (order.paid()) {
                kept.add(order);
            }
        }
        kept.sort(Comparator.comparingInt(Order::total).reversed());
        List<String> names = new ArrayList<>();
        for (Order order : kept) {
            names.add(order.customer());
        }
        System.out.println("vòng lặp: " + names);

        System.out.println("stream:   " + ORDERS.stream()
                .filter(Order::paid)
                .sorted(Comparator.comparingInt(Order::total).reversed())
                .map(Order::customer)
                .toList());

        System.out.println("tổng đã trả: " + ORDERS.stream().filter(Order::paid).mapToInt(Order::total).sum());
    }
}
