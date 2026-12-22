import java.util.function.Function;
import java.util.function.Supplier;

public class Misconceptions {
    public static void main(String[] args) {
        Supplier<String> greeting = () -> {
            System.out.println("  (đang chạy)");
            return "chào";
        };
        System.out.println("đã tạo, chưa chạy");
        System.out.println(greeting.get());

        Function<Integer, Integer> addOne = n -> n + 1;
        Function<Integer, Integer> triple = n -> n * 3;
        System.out.println("andThen " + addOne.andThen(triple).apply(2) + ", compose " + addOne.compose(triple).apply(2));
    }
}
