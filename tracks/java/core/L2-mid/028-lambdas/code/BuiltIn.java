import java.util.function.BiFunction;
import java.util.function.Consumer;
import java.util.function.Function;
import java.util.function.Predicate;
import java.util.function.Supplier;
import java.util.function.UnaryOperator;

public class BuiltIn {
    public static void main(String[] args) {
        Predicate<Integer> isAdult = age -> age >= 18;
        Function<String, Integer> length = String::length;
        Consumer<String> print = System.out::println;
        Supplier<StringBuilder> newBuilder = StringBuilder::new;
        UnaryOperator<Integer> addTax = price -> price + price / 10;
        BiFunction<Integer, Integer, Integer> multiply = (a, b) -> a * b;

        print.accept(isAdult.test(20) + " " + isAdult.negate().test(20));
        print.accept(length.apply("xin chào") + " " + multiply.apply(6, 7));
        print.accept(newBuilder.get().append("mới").toString());
        print.accept(addTax.andThen(price -> price + " đồng").apply(100));
    }
}
