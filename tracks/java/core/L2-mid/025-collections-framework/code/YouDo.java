import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class YouDo {
    /** Exercise 1: words grouped by length, shortest first. */
    static Map<Integer, List<String>> groupByLength(List<String> words) {
        Map<Integer, List<String>> groups = new TreeMap<>();
        for (String word : words) {
            groups.computeIfAbsent(word.length(), length -> new ArrayList<>()).add(word);
        }
        return groups;
    }

    /** Exercise 2: remember only the latest pages, newest first. */
    static class History {
        private final int capacity;
        private final Deque<String> pages = new ArrayDeque<>();

        History(int capacity) {
            this.capacity = capacity;
        }

        void visit(String page) {
            pages.remove(page);
            pages.addFirst(page);
            if (pages.size() > capacity) {
                pages.removeLast();
            }
        }

        List<String> latest() {
            return List.copyOf(pages);
        }
    }

    public static void main(String[] args) {
        System.out.println(groupByLength(List.of("trà", "bánh", "sữa", "mì")));
        History history = new History(2);
        for (String page : List.of("home", "cart", "home", "pay")) {
            history.visit(page);
        }
        System.out.println(history.latest());
    }
}
