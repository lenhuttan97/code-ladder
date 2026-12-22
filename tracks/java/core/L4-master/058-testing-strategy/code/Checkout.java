import java.io.IOException;

/** The business rule. It knows nothing about HTTP. */
class Checkout {
    enum Answer { ACCEPTED, NOT_ENOUGH, TRY_LATER }

    private final StockSource stock;

    Checkout(StockSource stock) {
        this.stock = stock;
    }

    Answer order(String product, int quantity) {
        if (quantity <= 0) {
            throw new IllegalArgumentException("quantity must be positive, got " + quantity);
        }
        try {
            return stock.amount(product) >= quantity ? Answer.ACCEPTED : Answer.NOT_ENOUGH;
        } catch (IOException error) {
            return Answer.TRY_LATER;
        }
    }
}
