import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MeasureCpu {
    static long work() {
        long sum = 0;
        for (long i = 0; i < 60_000_000L; i++) {
            sum += i * i % 7;
        }
        return sum;
    }

    static long millis(ExecutorService pool) {
        long start = System.nanoTime();
        try (pool) {
            for (int i = 0; i < 64; i++) {
                pool.submit(MeasureCpu::work);
            }
        }
        return (System.nanoTime() - start) / 1_000_000;
    }

    public static void main(String[] args) {
        work();
        int cores = Runtime.getRuntime().availableProcessors();
        System.out.println(cores + " platform threads: " + millis(Executors.newFixedThreadPool(cores)) + " ms");
        System.out.println("virtual threads:     " + millis(Executors.newVirtualThreadPerTaskExecutor()) + " ms");
    }
}
