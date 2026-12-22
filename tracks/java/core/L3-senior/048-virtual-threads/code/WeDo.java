import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.Semaphore;

public class WeDo {
    private static final Semaphore DATABASE = new Semaphore(10);

    static String query(int id) throws InterruptedException {
        DATABASE.acquire();
        try {
            Thread.sleep(5);
            return "row " + id;
        } finally {
            DATABASE.release();
        }
    }

    public static void main(String[] args) throws Exception {
        try (ExecutorService tasks = Executors.newVirtualThreadPerTaskExecutor()) {
            List<Future<String>> rows = new ArrayList<>();
            for (int id = 1; id <= 200; id++) {
                int current = id;
                rows.add(tasks.submit(() -> query(current)));
            }
            System.out.println(rows.getFirst().get() + ", " + rows.getLast().get());
        }
        System.out.println("free connections again: " + DATABASE.availablePermits());
    }
}
