import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

public class YouDo {
    /** Exercise 1: count words from many threads. */
    static Map<String, Integer> countWords(List<String> lines) throws InterruptedException {
        Map<String, Integer> counts = new ConcurrentHashMap<>();
        List<Thread> threads = new ArrayList<>();
        for (String line : lines) {
            threads.add(Thread.ofPlatform().start(() -> {
                for (String word : line.split(" ")) {
                    counts.merge(word, 1, Integer::sum);
                }
            }));
        }
        for (Thread thread : threads) {
            thread.join();
        }
        return counts;
    }

    /** Exercise 2: always lock the account with the smaller id first. */
    static class Wallet {
        final int id;
        int money;

        Wallet(int id, int money) {
            this.id = id;
            this.money = money;
        }
    }

    static void transfer(Wallet from, Wallet to, int amount) {
        Wallet first = from.id < to.id ? from : to;
        Wallet second = first == from ? to : from;
        synchronized (first) {
            synchronized (second) {
                from.money -= amount;
                to.money += amount;
            }
        }
    }

    /** Exercise 3: a worker that stops when it is interrupted. */
    static Thread ticker(int[] ticks) {
        return Thread.ofPlatform().start(() -> {
            while (!Thread.currentThread().isInterrupted()) {
                try {
                    ticks[0]++;
                    Thread.sleep(60_000);
                } catch (InterruptedException stopped) {
                    Thread.currentThread().interrupt();
                }
            }
        });
    }

    public static void main(String[] args) throws InterruptedException {
        Map<String, Integer> counts = countWords(List.of("a b a", "b a", "a"));
        System.out.println(new LinkedHashMap<>(Map.of("a", counts.get("a"))) + " b=" + counts.get("b"));

        Wallet lan = new Wallet(1, 1000);
        Wallet minh = new Wallet(2, 1000);
        Thread there = Thread.ofPlatform().start(() -> { for (int i = 0; i < 5000; i++) transfer(lan, minh, 1); });
        Thread back = Thread.ofPlatform().start(() -> { for (int i = 0; i < 5000; i++) transfer(minh, lan, 1); });
        there.join();
        back.join();
        System.out.println(lan.money + " " + minh.money);

        int[] ticks = {0};
        Thread worker = ticker(ticks);
        Thread.sleep(50);
        worker.interrupt();
        worker.join(1000);
        System.out.println("ticks " + ticks[0] + ", alive " + worker.isAlive());
    }
}
