public class OrderService {
    private final Notifier notifier;

    public OrderService(Notifier notifier) {
        this.notifier = notifier;
    }

    public void place(String product) {
        notifier.send("Đã đặt " + product);
    }
}
