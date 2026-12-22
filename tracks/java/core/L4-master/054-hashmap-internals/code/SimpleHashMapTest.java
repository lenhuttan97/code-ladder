import java.util.HashMap;
import java.util.Map;
import java.util.Random;

public class SimpleHashMapTest {
    public static void main(String[] args) {
        Random random = new Random(1);
        SimpleHashMap<Integer, Integer> ours = new SimpleHashMap<>();
        Map<Integer, Integer> real = new HashMap<>();
        for (int step = 0; step < 10_000; step++) {
            int key = random.nextInt(2_000) - 1_000;
            ours.put(key, step);
            real.put(key, step);
        }
        assert ours.size() == real.size();
        for (int key = -1_100; key < 1_100; key++) {
            assert java.util.Objects.equals(ours.get(key), real.get(key)) : key;
        }

        ours.put(null, 5);
        assert ours.get(null) == 5;
        assert ours.buckets() * 3 / 4 >= ours.size();
        System.out.println("ok");
    }
}
