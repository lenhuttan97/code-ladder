public class FallbackPayment implements PaymentMethod {
    private final PaymentMethod first;
    private final PaymentMethod second;

    public FallbackPayment(PaymentMethod first, PaymentMethod second) {
        this.first = first;
        this.second = second;
    }

    @Override
    public void charge(long amount) throws PaymentException {
        try {
            first.charge(amount);
        } catch (PaymentException e) {
            second.charge(amount);
        }
    }

    @Override
    public String name() {
        return first.name() + " hoặc " + second.name();
    }
}
