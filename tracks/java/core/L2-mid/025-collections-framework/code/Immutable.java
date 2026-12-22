import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Immutable {
    public static void main(String[] args) {
        List<String> source = new ArrayList<>(List.of("a"));
        List<String> view = Collections.unmodifiableList(source);
        List<String> copy = List.copyOf(source);
        source.add("b");
        System.out.println("view " + view + ", copy " + copy);
        try {
            copy.add("c");
        } catch (UnsupportedOperationException error) {
            System.out.println("copy không cho sửa: " + error.getClass().getSimpleName());
        }
    }
}
