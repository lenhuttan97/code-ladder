import java.util.List;
import java.util.stream.Stream;

public class Lazy {
    public static void main(String[] args) {
        Stream<Integer> pipeline = List.of(1, 2, 3, 4, 5).stream()
                .peek(n -> System.out.println("  xét " + n))
                .filter(n -> n % 2 == 0)
                .map(n -> n * 10);
        System.out.println("đã dựng dây chuyền");
        System.out.println("đầu tiên: " + pipeline.findFirst().orElseThrow());

        System.out.println(Stream.iterate(1, n -> n * 2).limit(8).toList());
    }
}
