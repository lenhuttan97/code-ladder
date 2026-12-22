import java.util.HashSet;
import java.util.Set;

/** The stock service did the work, but its answer got lost. The caller tries again. */
public class LostReply {
    static class StockService {
        int left = 10;
        private final Set<String> done = new HashSet<>();

        void take(int quantity) {
            left -= quantity;
        }

        void takeOnce(String orderId, int quantity) {
            if (done.add(orderId)) {
                left -= quantity;
            }
        }
    }

    public static void main(String[] args) {
        StockService plain = new StockService();
        plain.take(2);
        plain.take(2);
        System.out.println("retry without an id: " + plain.left + " left");

        StockService safe = new StockService();
        safe.takeOnce("order-1", 2);
        safe.takeOnce("order-1", 2);
        System.out.println("retry with an id:    " + safe.left + " left");
    }
}
