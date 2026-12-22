// Run with: java -Xmx32m BoundedCache
import java.util.LinkedHashMap;
import java.util.Map;

public class BoundedCache {
    static <K, V> Map<K, V> lru(int limit) {
        return new LinkedHashMap<>(16, 0.75f, true) {
            @Override
            protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
                return size() > limit;
            }
        };
    }

    public static void main(String[] args) {
        Map<Integer, byte[]> reports = lru(100);
        for (int orderId = 0; orderId < 1_000; orderId++) {
            reports.computeIfAbsent(orderId, id -> new byte[100_000]);
        }
        System.out.println("kept " + reports.size() + " of 1000 reports");

        Map<String, Integer> small = lru(2);
        small.put("tea", 1);
        small.put("milk", 2);
        small.get("tea");
        small.put("cake", 3);
        System.out.println(small.keySet());
    }
}
