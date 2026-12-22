import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MisconceptionPool {
    static long millis(ExecutorService pool) {
        long start = System.nanoTime();
        try (pool) {
            for (int i = 0; i < 40; i++) {
                pool.submit(() -> { Thread.sleep(20); return null; });
            }
        }
        return (System.nanoTime() - start) / 1_000_000;
    }

    public static void main(String[] args) {
        long pooled = millis(Executors.newFixedThreadPool(4, Thread.ofVirtual().factory()));
        long perTask = millis(Executors.newVirtualThreadPerTaskExecutor());
        System.out.println("4 pooled virtual threads take 10 rounds: " + (pooled >= 200));
        System.out.println("one per task takes one round:            " + (perTask < 150));
    }
}
