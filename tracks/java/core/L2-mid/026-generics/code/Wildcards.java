import java.util.ArrayList;
import java.util.Collection;
import java.util.List;

public class Wildcards {
    static double sum(Collection<? extends Number> numbers) {
        double total = 0;
        for (Number number : numbers) {
            total += number.doubleValue();
        }
        return total;
    }

    static void addSamples(Collection<? super Integer> target) {
        target.add(1);
        target.add(2);
    }

    public static void main(String[] args) {
        System.out.println(sum(List.of(1, 2)) + " " + sum(List.of(1.5, 2.5)));

        List<Number> numbers = new ArrayList<>(List.of(0.5));
        List<Object> anything = new ArrayList<>(List.of("x"));
        addSamples(numbers);
        addSamples(anything);
        System.out.println(numbers + " " + anything);
    }
}
