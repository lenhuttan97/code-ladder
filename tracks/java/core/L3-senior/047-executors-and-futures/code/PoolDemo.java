import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

public class PoolDemo {
    static int priceOf(String product) throws InterruptedException {
        Thread.sleep(50);
        if (product.equals("?")) {
            throw new IllegalArgumentException("unknown product");
        }
        return product.length() * 10;
    }

    public static void main(String[] args) throws InterruptedException {
        List<String> products = List.of("pen", "?", "book");
        try (ExecutorService pool = Executors.newFixedThreadPool(2)) {
            List<Future<Integer>> futures = new ArrayList<>();
            for (String product : products) {
                futures.add(pool.submit(() -> priceOf(product)));
            }
            for (int i = 0; i < products.size(); i++) {
                try {
                    System.out.println(products.get(i) + ": " + futures.get(i).get());
                } catch (ExecutionException error) {
                    System.out.println(products.get(i) + ": failed, " + error.getCause().getMessage());
                }
            }
        }
        System.out.println("pool closed");
    }
}
