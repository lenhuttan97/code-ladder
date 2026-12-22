public class PickupDelivery extends Delivery {
    public PickupDelivery() {
        super("quầy");
    }

    @Override
    public int fee(int kilometers) {
        return 0;
    }
}
