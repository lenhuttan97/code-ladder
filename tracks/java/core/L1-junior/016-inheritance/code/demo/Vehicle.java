public class Vehicle {
    private final String plate;
    private final int hourlyRate;

    public Vehicle(String plate, int hourlyRate) {
        this.plate = plate;
        this.hourlyRate = hourlyRate;
    }

    public int fee(int hours) {
        return hourlyRate * hours;
    }

    public String getPlate() {
        return plate;
    }
}
