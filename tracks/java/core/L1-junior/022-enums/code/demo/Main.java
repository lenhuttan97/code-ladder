public class Main {
    public static void main(String[] args) {
        for (Size size : Size.values()) {
            System.out.println("Trà " + size.getLabel() + ": " + size.priceFrom(20_000));
        }

        OrderStatus status = OrderStatus.PAID;
        System.out.println(status + " hủy được: " + status.canCancel());
        System.out.println("SHIPPED hủy được: " + OrderStatus.valueOf("SHIPPED").canCancel());
    }
}
