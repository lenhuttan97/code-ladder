public class Truck extends Vehicle {
    private final int tons;

    public Truck(String plate, int tons) {
        super(plate, 20_000);
        this.tons = tons;
    }

    @Override
    public int fee(int hours) {
        return super.fee(hours) + tons * 5_000;
    }

    public boolean needsWeighing() {
        return tons > 5;
    }
}
