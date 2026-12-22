public class Order {
    private final long total;
    private OrderStatus status = OrderStatus.NEW;

    public Order(long total) {
        if (total <= 0) {
            throw new IllegalArgumentException("Tổng tiền phải lớn hơn 0");
        }
        this.total = total;
    }

    public void pay(PaymentMethod method) throws PaymentException {
        if (status == OrderStatus.PAID) {
            throw new IllegalStateException("Đơn đã thanh toán");
        }
        try {
            method.charge(total);
            status = OrderStatus.PAID;
        } catch (PaymentException e) {
            status = OrderStatus.FAILED;
            throw e;
        }
    }

    public OrderStatus getStatus() {
        return status;
    }
}
