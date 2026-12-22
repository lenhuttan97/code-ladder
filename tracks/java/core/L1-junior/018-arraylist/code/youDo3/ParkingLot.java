import java.util.ArrayList;
import java.util.List;

public class ParkingLot {
    private final List<String> plates = new ArrayList<>();

    public void park(String plate) {
        plates.add(plate);
    }

    public void leave(String plate) {
        plates.remove(plate);
    }

    public boolean isParked(String plate) {
        return plates.contains(plate);
    }
}
