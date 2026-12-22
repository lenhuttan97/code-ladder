package invoice;

/** One product on an invoice. Money is in đồng, so whole numbers are enough. */
record InvoiceLine(String product, int quantity, long unitPrice) {
    InvoiceLine {
        if (product.isBlank() || quantity <= 0 || unitPrice < 0) {
            throw new IllegalArgumentException("invalid line: " + product + " x" + quantity + " @" + unitPrice);
        }
    }

    long total() {
        return quantity * unitPrice;
    }
}
