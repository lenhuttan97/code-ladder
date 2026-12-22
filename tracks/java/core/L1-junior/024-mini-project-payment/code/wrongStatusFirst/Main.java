public class Main {
    public static void main(String[] args) {
        BadOrder order = new BadOrder();
        try {
            order.pay(new WalletPayment(0));
        } catch (PaymentException e) {
            System.out.println(e.getMessage());
        }
        System.out.println("Đã trả: " + order.paid);
    }
}

class BadOrder {
    boolean paid;

    void pay(PaymentMethod method) throws PaymentException {
        paid = true;
        method.charge(50_000);
    }
}
