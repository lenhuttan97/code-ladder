import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.function.Consumer;

public class ObserverDemo {
    record OrderPlaced(int orderId, int total) {}

    static class OrderEvents {
        private final List<Consumer<OrderPlaced>> listeners = new CopyOnWriteArrayList<>();

        /** Returns the action that stops listening. */
        Runnable subscribe(Consumer<OrderPlaced> listener) {
            listeners.add(listener);
            return () -> listeners.remove(listener);
        }

        void publish(OrderPlaced event) {
            for (Consumer<OrderPlaced> listener : listeners) {
                try {
                    listener.accept(event);
                } catch (RuntimeException error) {
                    System.out.println("listener failed: " + error.getMessage());
                }
            }
        }
    }

    public static void main(String[] args) {
        OrderEvents events = new OrderEvents();
        Runnable stopMail = events.subscribe(event -> System.out.println("mail for order " + event.orderId()));
        events.subscribe(event -> { throw new IllegalStateException("statistics are down"); });
        events.subscribe(event -> System.out.println("points: " + event.total() / 10));

        events.publish(new OrderPlaced(1, 200));
        stopMail.run();
        events.publish(new OrderPlaced(2, 50));
    }
}
