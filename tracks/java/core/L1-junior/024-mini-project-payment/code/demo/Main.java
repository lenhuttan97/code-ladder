public class Main {
    public static void main(String[] args) {
        Order order = new Order(50_000);
        PaymentMethod[] attempts = {new WalletPayment(20_000), new CashPayment()};

        for (PaymentMethod method : attempts) {
            try {
                order.pay(method);
                System.out.println("Trả bằng " + method.name() + ": thành công");
            } catch (PaymentException e) {
                System.out.println("Trả bằng " + method.name() + ": " + e.getMessage());
            }
            System.out.println("Trạng thái: " + order.getStatus());
        }
    }
}
