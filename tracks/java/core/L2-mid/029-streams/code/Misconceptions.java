import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public class Misconceptions {
    static void attempt(String label, Runnable action) {
        try {
            action.run();
        } catch (RuntimeException error) {
            System.out.println(label + ": " + error.getClass().getSimpleName() + ": " + error.getMessage());
        }
    }

    public static void main(String[] args) {
        Stream<String> words = Stream.of("a", "b");
        words.count();
        attempt("dùng lại stream", words::count);

        attempt("toMap trùng khóa", () -> Stream.of("an", "bo").collect(Collectors.toMap(String::length, word -> word)));
        attempt("Optional.get khi rỗng", () -> Optional.empty().get());
        attempt("sửa kết quả của toList()", () -> Stream.of(1).toList().add(2));

        List<Integer> seen = new ArrayList<>();
        List.of(1, 2, 3).stream().map(seen::add);
        System.out.println("không có bước cuối thì không chạy: " + seen);
    }
}
