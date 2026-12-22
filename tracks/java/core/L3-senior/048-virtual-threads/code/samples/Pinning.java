import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.locks.ReentrantLock;

/** Run with one carrier thread, so that a pinned virtual thread blocks everybody. */
public class Pinning {
    interface Waiting { void run() throws InterruptedException; }

    static long millis(Waiting waiting) {
        long start = System.nanoTime();
        try (ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 5; i++) {
                pool.submit(() -> { waiting.run(); return null; });
            }
        }
        return (System.nanoTime() - start) / 1_000_000;
    }

    public static void main(String[] args) {
        long withSynchronized = millis(() -> {
            synchronized (new Object()) { Thread.sleep(50); }
        });
        long withLock = millis(() -> {
            ReentrantLock lock = new ReentrantLock();
            lock.lock();
            try { Thread.sleep(50); } finally { lock.unlock(); }
        });
        System.out.println("synchronized: one after the other: " + (withSynchronized >= 250));
        System.out.println("ReentrantLock: together:           " + (withLock < 150));
    }
}
