import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public class Collecting {
    record Order(String customer, int total, boolean paid) {}

    public static void main(String[] args) {
        List<Order> orders = List.of(
                new Order("Lan", 120, true), new Order("Minh", 80, false),
                new Order("Hoa", 200, true), new Order("Lan", 45, true));

        Map<String, Integer> spending = orders.stream()
                .collect(Collectors.groupingBy(Order::customer, TreeMap::new, Collectors.summingInt(Order::total)));
        System.out.println(spending);

        Map<Boolean, Long> counts = orders.stream()
                .collect(Collectors.partitioningBy(Order::paid, Collectors.counting()));
        System.out.println(counts);

        System.out.println(orders.stream().map(Order::customer).distinct().collect(Collectors.joining(", ", "[", "]")));
    }
}
