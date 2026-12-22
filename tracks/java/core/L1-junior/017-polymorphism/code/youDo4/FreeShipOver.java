public class FreeShipOver extends Delivery {
    private final int orderTotal;

    public FreeShipOver(String address, int orderTotal) {
        super(address);
        this.orderTotal = orderTotal;
    }

    @Override
    public int fee(int kilometers) {
        if (orderTotal >= 300_000) {
            return 0;
        }
        return super.fee(kilometers);
    }
}
