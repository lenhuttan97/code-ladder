import java.util.HashMap;
import java.util.Map;

/** One process, two modules. Orders knows only the Stock interface, never the map behind it. */
public class ModularShop {
    interface Stock {
        boolean take(String product, int quantity);
    }

    static final class StockModule implements Stock {
        private final Map<String, Integer> amounts = new HashMap<>(Map.of("tea", 3));

        @Override
        public boolean take(String product, int quantity) {
            int left = amounts.getOrDefault(product, 0) - quantity;
            if (left < 0) {
                return false;
            }
            amounts.put(product, left);
            return true;
        }
    }

    static final class OrdersModule {
        private final Stock stock;
        private int orders;

        OrdersModule(Stock stock) {
            this.stock = stock;
        }

        String order(String product, int quantity) {
            return stock.take(product, quantity) ? "order " + ++orders : "not enough " + product;
        }
    }

    public static void main(String[] args) {
        OrdersModule orders = new OrdersModule(new StockModule());
        System.out.println(orders.order("tea", 2));
        System.out.println(orders.order("tea", 2));
    }
}
