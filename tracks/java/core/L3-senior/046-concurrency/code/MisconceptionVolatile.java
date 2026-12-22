import java.util.concurrent.atomic.AtomicInteger;

public class MisconceptionVolatile {
    static volatile int visits = 0;
    static final AtomicInteger atomic = new AtomicInteger();

    public static void main(String[] args) throws InterruptedException {
        Runnable work = () -> {
            for (int i = 0; i < 200_000; i++) {
                visits++;
                atomic.incrementAndGet();
            }
        };
        Thread first = new Thread(work);
        Thread second = new Thread(work);
        first.start();
        second.start();
        first.join();
        second.join();
        System.out.println("volatile is enough for ++: " + (visits == 400_000) + ", atomic: " + atomic);
    }
}
