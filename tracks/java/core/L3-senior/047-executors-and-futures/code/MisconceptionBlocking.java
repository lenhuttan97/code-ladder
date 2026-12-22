import java.util.List;
import java.util.concurrent.CompletableFuture;

public class MisconceptionBlocking {
    static int load(int id) {
        try {
            Thread.sleep(50);
        } catch (InterruptedException stopped) {
            Thread.currentThread().interrupt();
        }
        return id * 10;
    }

    static long millis(Runnable work) {
        long start = System.nanoTime();
        work.run();
        return (System.nanoTime() - start) / 1_000_000;
    }

    public static void main(String[] args) {
        List<Integer> ids = List.of(1, 2, 3, 4);
        long joinedInside = millis(() -> ids.stream()
                .map(id -> CompletableFuture.supplyAsync(() -> load(id)).join())
                .toList());
        long joinedAfter = millis(() -> {
            List<CompletableFuture<Integer>> futures =
                    ids.stream().map(id -> CompletableFuture.supplyAsync(() -> load(id))).toList();
            futures.forEach(CompletableFuture::join);
        });
        System.out.println("join in the same stream is one by one: " + (joinedInside >= 200));
        System.out.println("start all, then join is faster:        " + (joinedAfter < 150));
    }
}
