// Run with: java -Xmx64m -Xmn24m -XX:+UseSerialGC Generations
import java.lang.management.GarbageCollectorMXBean;
import java.lang.management.ManagementFactory;

public class Generations {
    public static void main(String[] args) {
        long bytes = 0;
        for (int request = 0; request < 200_000; request++) {
            byte[] temporary = new byte[10_000];
            bytes += temporary.length;
        }
        System.out.println("allocated " + bytes / 1_000_000 + " MB in a 64 MB heap");
        for (GarbageCollectorMXBean collector : ManagementFactory.getGarbageCollectorMXBeans()) {
            String often = collector.getCollectionCount() > 20 ? "many times" : collector.getCollectionCount() + " times";
            System.out.println(collector.getName() + ": " + often);
        }
    }
}
