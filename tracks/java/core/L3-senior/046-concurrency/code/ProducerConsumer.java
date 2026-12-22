import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

public class ProducerConsumer {
    private static final String STOP = "STOP";

    public static void main(String[] args) throws InterruptedException {
        BlockingQueue<String> queue = new ArrayBlockingQueue<>(2);
        int[] longest = {0};

        Thread cook = Thread.ofPlatform().start(() -> {
            try {
                for (int i = 1; i <= 5; i++) {
                    queue.put("phở " + i);
                    longest[0] = Math.max(longest[0], queue.size());
                }
                queue.put(STOP);
            } catch (InterruptedException stopped) {
                Thread.currentThread().interrupt();
            }
        });

        for (String dish = queue.take(); !dish.equals(STOP); dish = queue.take()) {
            System.out.println("serve " + dish);
            Thread.sleep(10);
        }
        cook.join();
        System.out.println("never more than 2 waiting: " + (longest[0] <= 2));
    }
}
