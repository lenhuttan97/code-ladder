import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.ReentrantLock;

public class MisconceptionTwoLocks {
    static final ReentrantLock lan = new ReentrantLock();
    static final ReentrantLock minh = new ReentrantLock();
    static final CountDownLatch bothHoldOne = new CountDownLatch(2);

    static Thread transfer(ReentrantLock from, ReentrantLock to, boolean[] stuck, int index) {
        return Thread.ofPlatform().start(() -> {
            from.lock();
            try {
                bothHoldOne.countDown();
                bothHoldOne.await();
                boolean got = to.tryLock(100, TimeUnit.MILLISECONDS);
                stuck[index] = !got;
                if (got) {
                    to.unlock();
                }
                Thread.sleep(150);
            } catch (InterruptedException stopped) {
                Thread.currentThread().interrupt();
            } finally {
                from.unlock();
            }
        });
    }

    public static void main(String[] args) throws InterruptedException {
        boolean[] stuck = new boolean[2];
        Thread first = transfer(lan, minh, stuck, 0);
        Thread second = transfer(minh, lan, stuck, 1);
        first.join();
        second.join();
        System.out.println("each waits for the other: " + (stuck[0] && stuck[1]));
    }
}
