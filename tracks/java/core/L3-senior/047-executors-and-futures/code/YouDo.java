import java.util.List;
import java.util.concurrent.Callable;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Semaphore;
import java.util.concurrent.atomic.AtomicInteger;

public class YouDo {
    record Page(String profile, String orders) {}

    /** Exercise 1: the profile is required, the orders are optional. */
    static Page loadPage(Callable<String> profile, Callable<String> orders, ExecutorService pool) {
        CompletableFuture<String> optional = async(orders, pool).exceptionally(error -> "(không tải được)");
        return async(profile, pool).thenCombine(optional, Page::new).join();
    }

    private static <T> CompletableFuture<T> async(Callable<T> work, ExecutorService pool) {
        return CompletableFuture.supplyAsync(() -> {
            try {
                return work.call();
            } catch (Exception error) {
                throw new IllegalStateException(error);
            }
        }, pool);
    }

    /** Exercise 2: the first good answer; fails only when every server fails. */
    static String fastest(List<Callable<String>> servers, ExecutorService pool) throws InterruptedException {
        try {
            return pool.invokeAny(servers);
        } catch (ExecutionException everyServerFailed) {
            return "no answer";
        }
    }

    /** Exercise 3: at most `limit` calls to the partner at the same time. */
    static int mostAtOnce(int jobs, int limit) {
        Semaphore permits = new Semaphore(limit);
        AtomicInteger running = new AtomicInteger();
        AtomicInteger most = new AtomicInteger();
        try (ExecutorService pool = Executors.newCachedThreadPool()) {
            for (int i = 0; i < jobs; i++) {
                pool.submit(() -> {
                    permits.acquire();
                    try {
                        most.accumulateAndGet(running.incrementAndGet(), Math::max);
                        Thread.sleep(5);
                        running.decrementAndGet();
                    } finally {
                        permits.release();
                    }
                    return null;
                });
            }
        }
        return most.get();
    }

    public static void main(String[] args) throws InterruptedException {
        Callable<String> down = () -> { throw new java.io.IOException("down"); };
        try (ExecutorService pool = Executors.newFixedThreadPool(4)) {
            System.out.println(loadPage(() -> "Lan", down, pool));
            System.out.println(fastest(List.of(down, () -> { Thread.sleep(20); return "mirror 2"; }), pool));
            System.out.println(fastest(List.of(down, down), pool));
        }
        System.out.println("at most 3 at once: " + (mostAtOnce(20, 3) <= 3));
    }
}
