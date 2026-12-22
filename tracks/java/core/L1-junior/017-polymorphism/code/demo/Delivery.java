public class Delivery {
    private final String address;

    public Delivery(String address) {
        this.address = address;
    }

    public int fee(int kilometers) {
        return 5_000 * kilometers;
    }

    @Override
    public String toString() {
        return "Giao tới " + address;
    }
}
