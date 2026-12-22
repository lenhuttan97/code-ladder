import java.util.EnumMap;
import java.util.List;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Map<OrderStatus, Integer> counts = new EnumMap<>(OrderStatus.class);
        for (OrderStatus status : List.of(OrderStatus.PAID, OrderStatus.NEW, OrderStatus.PAID)) {
            counts.merge(status, 1, Integer::sum);
        }
        System.out.println(counts);
    }
}
