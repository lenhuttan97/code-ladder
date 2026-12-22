public class Main {
    public static void main(String[] args) throws PaymentException {
        Order order = new Order(50_000);
        order.pay(new CashPayment());
        order.pay(new CashPayment());
    }
}
