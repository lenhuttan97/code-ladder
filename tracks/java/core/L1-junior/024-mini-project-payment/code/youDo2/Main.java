public class Main {
    public static void main(String[] args) throws PaymentException {
        Order order = new Order(50_000);
        order.pay(new FallbackPayment(new WalletPayment(10_000), new CashPayment()));
        System.out.println(order.getStatus());
    }
}
