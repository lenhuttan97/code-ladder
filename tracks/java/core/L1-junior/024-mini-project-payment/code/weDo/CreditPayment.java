public class CreditPayment implements PaymentMethod {
    private final long limit;
    private long debt;

    public CreditPayment(long limit) {
        this.limit = limit;
    }

    @Override
    public void charge(long amount) throws PaymentException {
        if (debt + amount > limit) {
            throw new PaymentException("Vượt hạn mức " + limit);
        }
        debt += amount;
    }

    @Override
    public String name() {
        return "thẻ trả sau";
    }
}
