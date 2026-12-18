import java.util.HashMap;
import java.util.Map;

public class FixedKey {
    record Point(int x, int y) {}

    public static void main(String[] args) {
        Map<Point, String> map = new HashMap<>();
        map.put(new Point(1, 2), "A");
        System.out.println("get(new Point(1, 2)) = " + map.get(new Point(1, 2)));
    }
}
