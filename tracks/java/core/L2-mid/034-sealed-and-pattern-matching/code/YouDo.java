import java.util.List;

public class YouDo {
    sealed interface OrderEvent {}

    record Created(long total) implements OrderEvent {}

    record Paid(long amount) implements OrderEvent {}

    record Refunded(long amount, String reason) implements OrderEvent {}

    record Cancelled() implements OrderEvent {}

    record Balance(long total, long paid, boolean open) {
        Balance after(OrderEvent event) {
            return switch (event) {
                case Created(long newTotal) -> new Balance(newTotal, 0, true);
                case Paid(long amount) when !open -> throw new IllegalStateException("đơn đã hủy");
                case Paid(long amount) -> new Balance(total, paid + amount, true);
                case Refunded(long amount, String reason) -> new Balance(total, paid - amount, open);
                case Cancelled() -> new Balance(total, paid, false);
            };
        }
    }

    static Balance replay(List<OrderEvent> events) {
        Balance balance = new Balance(0, 0, false);
        for (OrderEvent event : events) {
            balance = balance.after(event);
        }
        return balance;
    }

    public static void main(String[] args) {
        System.out.println(replay(List.of(new Created(100), new Paid(60), new Paid(40), new Refunded(10, "vỡ ly"))));
        try {
            replay(List.of(new Created(100), new Cancelled(), new Paid(100)));
        } catch (IllegalStateException error) {
            System.out.println(error.getMessage());
        }
    }
}
