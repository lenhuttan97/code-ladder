import java.util.HashMap;
import java.util.List;
import java.util.ArrayList;
import java.util.Map;

public class BrokenKey {
    static class Point {
        final int x, y;
        Point(int x, int y) { this.x = x; this.y = y; }
    }

    public static void main(String[] args) {
        Map<Point, String> map = new HashMap<>();
        map.put(new Point(1, 2), "A");
        System.out.println("get(new Point(1, 2)) = " + map.get(new Point(1, 2)));

        Map<List<Integer>, String> byList = new HashMap<>();
        List<Integer> key = new ArrayList<>(List.of(1, 2));
        byList.put(key, "B");
        key.add(3);
        System.out.println("sau khi sua key = " + byList.get(key));
    }
}
