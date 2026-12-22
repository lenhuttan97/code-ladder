import java.util.Map;

/** Used by the fast tests of everything that needs stock. */
record FakeStockSource(Map<String, Integer> amounts) implements StockSource {
    @Override
    public int amount(String product) {
        return amounts.getOrDefault(product, 0);
    }
}
