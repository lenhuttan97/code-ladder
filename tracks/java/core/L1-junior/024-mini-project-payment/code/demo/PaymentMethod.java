public interface PaymentMethod {
    void charge(long amount) throws PaymentException;

    String name();
}
