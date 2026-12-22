public class CashPayment implements PaymentMethod {
    @Override
    public void charge(long amount) {
        System.out.println("Thu " + amount + " tiền mặt");
    }

    @Override
    public String name() {
        return "tiền mặt";
    }
}
