import java.time.Duration;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.atomic.AtomicInteger;

public class Demo {
    static long millis(ExecutorService pool, int tasks) {
        AtomicInteger done = new AtomicInteger();
        long start = System.nanoTime();
        try (pool) {
            for (int i = 0; i < tasks; i++) {
                pool.submit(() -> {
                    Thread.sleep(Duration.ofMillis(100));
                    return done.incrementAndGet();
                });
            }
        }
        if (done.get() != tasks) {
            throw new IllegalStateException("lost tasks");
        }
        return (System.nanoTime() - start) / 1_000_000;
    }

    public static void main(String[] args) {
        long pool = millis(Executors.newFixedThreadPool(100), 1_000);
        long virtual = millis(Executors.newVirtualThreadPerTaskExecutor(), 10_000);
        System.out.println("100 platform threads, 1000 waits of 100 ms:  at least 1 second: " + (pool >= 1_000));
        System.out.println("virtual threads, 10000 waits of 100 ms:      under 1 second:    " + (virtual < 1_000));
        Thread thread = Thread.ofVirtual().name("order-1").start(() -> {});
        System.out.println(thread.isVirtual() + " " + thread.getName());
    }
}
