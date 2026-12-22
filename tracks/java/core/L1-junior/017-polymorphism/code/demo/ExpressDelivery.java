public class ExpressDelivery extends Delivery {
    public ExpressDelivery(String address) {
        super(address);
    }

    @Override
    public int fee(int kilometers) {
        return super.fee(kilometers) * 2;
    }

    @Override
    public String toString() {
        return super.toString() + " (nhanh)";
    }
}
