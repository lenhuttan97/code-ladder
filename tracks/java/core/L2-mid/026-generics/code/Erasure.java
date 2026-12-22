import java.util.ArrayList;
import java.util.List;

public class Erasure {
    @SuppressWarnings({"rawtypes", "unchecked"})
    public static void main(String[] args) {
        System.out.println(new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass());

        List<String> names = new ArrayList<>();
        List raw = names;
        raw.add(42);
        System.out.println("đã thêm được số vào List<String>: " + names);
        try {
            String first = names.get(0);
            System.out.println(first);
        } catch (ClassCastException error) {
            System.out.println("nổ ở chỗ khác: " + error.getClass().getSimpleName());
        }
    }
}
