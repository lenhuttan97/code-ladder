import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.IntBinaryOperator;
import java.util.function.Predicate;
import java.util.function.Supplier;

public class YouDo {
    @FunctionalInterface
    interface Discount {
        int apply(int price);

        static Discount percent(int percent) {
            return price -> price - price * percent / 100;
        }

        default Discount then(Discount next) {
            return price -> next.apply(apply(price));
        }
    }

    static final Map<String, IntBinaryOperator> OPERATIONS = new LinkedHashMap<>();
    static {
        OPERATIONS.put("+", (a, b) -> a + b);
        OPERATIONS.put("-", (a, b) -> a - b);
        OPERATIONS.put("*", (a, b) -> a * b);
    }

    static int calculate(int a, String symbol, int b) {
        IntBinaryOperator operation = OPERATIONS.get(symbol);
        if (operation == null) {
            throw new IllegalArgumentException("không biết phép " + symbol);
        }
        return operation.applyAsInt(a, b);
    }

    static <T> T orElse(T value, Supplier<T> fallback) {
        return value != null ? value : fallback.get();
    }

    static Predicate<String> all(List<Predicate<String>> rules) {
        return text -> {
            for (Predicate<String> rule : rules) {
                if (!rule.test(text)) {
                    return false;
                }
            }
            return true;
        };
    }

    public static void main(String[] args) {
        System.out.println(Discount.percent(10).then(price -> price - 5000).apply(100_000));
        System.out.println(calculate(6, "*", 7) + " " + calculate(6, "-", 7));
        System.out.println(orElse("có sẵn", () -> {
            throw new IllegalStateException("không được chạy tới đây");
        }));
        Predicate<String> strong = all(List.of(text -> text.length() >= 8, text -> text.chars().anyMatch(Character::isDigit)));
        System.out.println(strong.test("matkhau1") + " " + strong.test("matkhau"));
    }
}
