import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.stream.Collectors;

public class YouDo {
    static List<Map.Entry<String, Long>> topWords(String text, int count) {
        Map<String, Long> counts = Arrays.stream(text.toLowerCase().split("\\s+"))
                .filter(word -> !word.isBlank())
                .collect(Collectors.groupingBy(word -> word, Collectors.counting()));
        return counts.entrySet().stream()
                .sorted(Map.Entry.<String, Long>comparingByValue(Comparator.reverseOrder())
                        .thenComparing(Map.Entry.comparingByKey()))
                .limit(count)
                .toList();
    }

    record Order(String id, List<String> products) {}

    static List<String> productsSold(List<Order> orders) {
        return orders.stream().flatMap(order -> order.products().stream()).distinct().sorted().toList();
    }

    static Optional<String> longest(List<String> words) {
        return words.stream().max(Comparator.comparingInt(String::length));
    }

    public static void main(String[] args) {
        System.out.println(topWords("một hai một ba hai một", 2));
        System.out.println(productsSold(List.of(
                new Order("1", List.of("trà", "bánh")), new Order("2", List.of("trà", "sữa")))));
        System.out.println(longest(List.of("cam", "xoài")) + " " + longest(List.of()));
    }
}
