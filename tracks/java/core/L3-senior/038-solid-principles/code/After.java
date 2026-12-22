import java.util.ArrayList;
import java.util.List;

public class After {
    interface Discount {
        int apply(int price);
    }

    interface OrderStore {
        void save(String line);
    }

    interface Notifier {
        void send(String text);
    }

    static class OrderService {
        private final OrderStore store;
        private final Notifier notifier;

        OrderService(OrderStore store, Notifier notifier) {
            this.store = store;
            this.notifier = notifier;
        }

        int place(String product, int price, Discount discount) {
            int total = discount.apply(price);
            store.save(product + ":" + total);
            notifier.send(product + " " + total);
            return total;
        }
    }

    static final Discount GOLD = price -> price * 80 / 100;
    static final Discount NONE = price -> price;

    public static void main(String[] args) {
        List<String> saved = new ArrayList<>();
        List<String> sent = new ArrayList<>();
        OrderService service = new OrderService(saved::add, sent::add);

        System.out.println(service.place("book", 100, GOLD));
        System.out.println(service.place("pen", 10, NONE));

        Discount blackFriday = price -> price / 2;
        System.out.println(service.place("lamp", 60, blackFriday));
        System.out.println(saved + " " + sent.size());
    }
}
