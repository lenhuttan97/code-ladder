import java.util.List;
import java.util.function.Function;

public class Demo {
    static class Box<T> {
        private final T content;

        Box(T content) {
            this.content = content;
        }

        T open() {
            return content;
        }

        <R> Box<R> map(Function<T, R> change) {
            return new Box<>(change.apply(content));
        }
    }

    static <T> T last(List<T> items) {
        if (items.isEmpty()) {
            throw new IllegalArgumentException("danh sách rỗng");
        }
        return items.get(items.size() - 1);
    }

    public static void main(String[] args) {
        Box<String> name = new Box<>("Lan");
        String text = name.open();
        int length = name.map(String::length).open();
        System.out.println(text + " " + length);

        String city = last(List.of("Huế", "Đà Nẵng"));
        int number = last(List.of(3, 5, 8));
        System.out.println(city + " " + number);
    }
}
