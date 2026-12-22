public class InsufficientFundsException extends RuntimeException {
    private final long missing;

    public InsufficientFundsException(long missing) {
        super("Thiếu " + missing + " đồng");
        this.missing = missing;
    }

    public long getMissing() {
        return missing;
    }
}
