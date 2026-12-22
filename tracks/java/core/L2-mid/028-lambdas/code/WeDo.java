import java.util.ArrayList;
import java.util.List;
import java.util.function.Function;

public class WeDo {
    static <T, R> List<R> map(List<T> items, Function<T, R> change) {
        List<R> result = new ArrayList<>();
        for (T item : items) {
            result.add(change.apply(item));
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(map(List.of("trà", "bánh"), word -> word.toUpperCase()));
        System.out.println(map(List.of("trà", "bánh"), String::length));
    }
}
