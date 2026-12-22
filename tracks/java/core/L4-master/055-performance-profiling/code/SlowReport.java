import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class SlowReport {
    record Order(int customer, int total) {}

    static List<Order> orders(int count) {
        List<Order> orders = new ArrayList<>();
        for (int n = 0; n < count; n++) {
            orders.add(new Order(n % 2_000, n % 90));
        }
        return orders;
    }

    static List<Integer> customers(List<Order> orders) {
        List<Integer> found = new ArrayList<>();
        for (Order order : orders) {
            if (!found.contains(order.customer())) {
                found.add(order.customer());
            }
        }
        return found;
    }

    static int totalFor(List<Order> orders, int customer) {
        int total = 0;
        for (Order order : orders) {
            if (order.customer() == customer) {
                total += order.total();
            }
        }
        return total;
    }

    static Map<Integer, Integer> build(List<Order> orders) {
        Map<Integer, Integer> report = new TreeMap<>();
        for (int customer : customers(orders)) {
            report.put(customer, totalFor(orders, customer));
        }
        return report;
    }

    public static void main(String[] args) {
        int rounds = args.length > 0 ? Integer.parseInt(args[0]) : 1;
        List<Order> orders = orders(20_000);
        Map<Integer, Integer> report = Map.of();
        for (int round = 0; round < rounds; round++) {
            report = build(orders);
        }
        System.out.println(report.size() + " customers, customer 7 paid " + report.get(7));
    }
}
