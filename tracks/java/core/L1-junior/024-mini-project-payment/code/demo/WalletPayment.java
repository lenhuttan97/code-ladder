public class WalletPayment implements PaymentMethod {
    private long balance;

    public WalletPayment(long balance) {
        this.balance = balance;
    }

    @Override
    public void charge(long amount) throws PaymentException {
        if (amount > balance) {
            throw new PaymentException("Ví thiếu " + (amount - balance));
        }
        balance -= amount;
    }

    @Override
    public String name() {
        return "ví điện tử";
    }
}
