public class Main {
    public static void main(String[] args) {
        PaymentMethod card = new CreditPayment(100_000);
        for (long total : new long[] {70_000, 40_000}) {
            Order order = new Order(total);
            try {
                order.pay(card);
            } catch (PaymentException e) {
                System.out.println(e.getMessage());
            }
            System.out.println(total + ": " + order.getStatus());
        }
    }
}
