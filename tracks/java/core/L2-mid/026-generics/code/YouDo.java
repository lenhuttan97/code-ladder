import java.util.ArrayList;
import java.util.Collection;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.NoSuchElementException;
import java.util.function.Function;

public class YouDo {
    static class Stack<T> {
        private final List<T> items = new ArrayList<>();

        void push(T item) {
            items.add(item);
        }

        T pop() {
            if (items.isEmpty()) {
                throw new NoSuchElementException("stack rỗng");
            }
            return items.remove(items.size() - 1);
        }
    }

    static <K, V> Map<K, V> indexBy(Collection<V> values, Function<? super V, ? extends K> getKey) {
        Map<K, V> index = new HashMap<>();
        for (V value : values) {
            V previous = index.put(getKey.apply(value), value);
            if (previous != null) {
                throw new IllegalArgumentException("trùng khóa: " + previous + " và " + value);
            }
        }
        return index;
    }

    static <T extends Comparable<? super T>> boolean isSorted(List<T> items) {
        for (int i = 1; i < items.size(); i++) {
            if (items.get(i - 1).compareTo(items.get(i)) > 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        Stack<String> stack = new Stack<>();
        stack.push("a");
        stack.push("b");
        System.out.println(stack.pop() + stack.pop());

        System.out.println(indexBy(List.of("trà", "bánh"), String::length).get(4));
        try {
            indexBy(List.of("trà", "sữa"), String::length);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
        System.out.println(isSorted(List.of(1, 2, 2)) + " " + isSorted(List.of("b", "a")));
    }
}
