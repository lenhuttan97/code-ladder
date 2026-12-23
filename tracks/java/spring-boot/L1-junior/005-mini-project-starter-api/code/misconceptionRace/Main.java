package misconceptionRace;

import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.CyclicBarrier;

public class Main {
    static final Map<Long, String> borrowers = new HashMap<>();
    static final CyclicBarrier bothChecked = new CyclicBarrier(2);
    static int accepted;

    static void lend(String borrower) {
        try {
            boolean free = !borrowers.containsKey(1L);
            bothChecked.await(); // force the bad timing: both threads have checked before either writes
            if (free) {
                synchronized (borrowers) {
                    borrowers.put(1L, borrower);
                    accepted++;
                }
            }
        } catch (Exception error) {
            throw new IllegalStateException(error);
        }
    }

    public static void main(String[] args) throws InterruptedException {
        var first = new Thread(() -> lend("Code Ladder"));
        var second = new Thread(() -> lend("B"));
        first.start();
        second.start();
        first.join();
        second.join();
        System.out.println("số lượt mượn được chấp nhận cho một cuốn: " + accepted);
    }
}
