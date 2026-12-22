import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

public class Completable {
    static <T> T slow(T value, int millis) {
        try {
            Thread.sleep(millis);
        } catch (InterruptedException stopped) {
            Thread.currentThread().interrupt();
        }
        return value;
    }

    public static void main(String[] args) {
        try (ExecutorService io = Executors.newFixedThreadPool(4)) {
            CompletableFuture<Integer> price = CompletableFuture.supplyAsync(() -> slow(100, 60), io);
            CompletableFuture<Integer> discount = CompletableFuture.supplyAsync(() -> slow(20, 40), io);

            CompletableFuture<String> label = price
                    .thenCombine(discount, (p, d) -> p - d)
                    .thenApply(total -> "total " + total);
            System.out.println(label.join());

            CompletableFuture<String> user = CompletableFuture.supplyAsync(() -> 7, io)
                    .thenCompose(id -> CompletableFuture.supplyAsync(() -> slow("user " + id, 10), io));
            System.out.println(user.join());

            CompletableFuture<String> ads = CompletableFuture
                    .supplyAsync(() -> slow("ads", 2_000), io)
                    .completeOnTimeout("no ads", 50, TimeUnit.MILLISECONDS);
            System.out.println(ads.join());

            CompletableFuture<Integer> broken = CompletableFuture
                    .<Integer>supplyAsync(() -> { throw new IllegalStateException("stock service is down"); }, io)
                    .exceptionally(error -> {
                        System.out.println("log: " + error.getCause().getMessage());
                        return 0;
                    });
            System.out.println("stock " + broken.join());
            io.shutdownNow();
        }
    }
}
