import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

public class MisconceptionSilent {
    public static void main(String[] args) {
        Future<?> forgotten;
        try (ExecutorService pool = Executors.newSingleThreadExecutor()) {
            forgotten = pool.submit(() -> { throw new IllegalStateException("could not save"); });
        }
        System.out.println("program ends normally");
        System.out.println(forgotten.state() + ": " + forgotten.exceptionNow().getMessage());
    }
}
