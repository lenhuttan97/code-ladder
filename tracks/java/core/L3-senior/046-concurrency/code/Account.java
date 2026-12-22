import java.util.ArrayList;
import java.util.List;

public class Account {
    private int balance;

    Account(int balance) {
        this.balance = balance;
    }

    synchronized boolean withdraw(int amount) {
        if (balance < amount) {
            return false;
        }
        Thread.yield();
        balance -= amount;
        return true;
    }

    synchronized int balance() {
        return balance;
    }

    public static void main(String[] args) throws InterruptedException {
        Account account = new Account(100);
        int[] successes = new int[8];
        List<Thread> threads = new ArrayList<>();
        for (int i = 0; i < successes.length; i++) {
            int index = i;
            threads.add(Thread.ofPlatform().start(() -> successes[index] = account.withdraw(30) ? 1 : 0));
        }
        for (Thread thread : threads) {
            thread.join();
        }
        System.out.println("withdrawn " + java.util.Arrays.stream(successes).sum() + " times, left " + account.balance());
    }
}
