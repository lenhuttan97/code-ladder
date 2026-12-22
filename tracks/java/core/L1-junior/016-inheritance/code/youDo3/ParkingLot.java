public class ParkingLot {
    private final Vehicle[] vehicles;
    private int count;

    public ParkingLot(int capacity) {
        vehicles = new Vehicle[capacity];
    }

    public boolean park(Vehicle vehicle) {
        if (count == vehicles.length) {
            return false;
        }
        vehicles[count] = vehicle;
        count++;
        return true;
    }

    public int totalFee(int hours) {
        int total = 0;
        for (int i = 0; i < count; i++) {
            total += vehicles[i].fee(hours);
        }
        return total;
    }
}
