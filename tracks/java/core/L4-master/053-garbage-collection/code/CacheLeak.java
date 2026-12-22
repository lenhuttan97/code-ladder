// Run with: java -Xmx32m CacheLeak
import java.util.HashMap;
import java.util.Map;

public class CacheLeak {
    static final Map<Integer, byte[]> REPORTS = new HashMap<>();

    static byte[] report(int orderId) {
        return REPORTS.computeIfAbsent(orderId, id -> new byte[100_000]);
    }

    public static void main(String[] args) {
        try {
            for (int orderId = 0; orderId < 1_000; orderId++) {
                report(orderId);
            }
        } catch (OutOfMemoryError error) {
            boolean manyKept = REPORTS.size() > 100;
            REPORTS.clear();
            System.out.println(error + ", more than 100 reports kept: " + manyKept);
        }
    }
}
