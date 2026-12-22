import java.util.Map;

public class WrongFake {
    /** Throws for an unknown product, while the real service returns 0. */
    record Fake(Map<String, Integer> amounts) implements StockSource {
        @Override
        public int amount(String product) {
            return amounts.get(product);
        }
    }

    public static void main(String[] args) {
        try {
            System.out.println(new Checkout(new Fake(Map.of("tea", 3))).order("cake", 1));
        } catch (NullPointerException error) {
            System.out.println("fake:     NullPointerException");
        }
        System.out.println("contract: " + new Checkout(new FakeStockSource(Map.of("tea", 3))).order("cake", 1));
    }
}
