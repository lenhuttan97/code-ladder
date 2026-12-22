import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.TreeSet;

public class Misconceptions {
    record Product(String name, int price) {}

    public static void main(String[] args) {
        List<Integer> numbers = new ArrayList<>(List.of(2_000_000_000, -2_000_000_000, 1));
        numbers.sort((a, b) -> a - b);
        System.out.println("a - b bị tràn: " + numbers);
        numbers.sort(Integer::compare);
        System.out.println("Integer.compare: " + numbers);

        TreeSet<Product> byPrice = new TreeSet<>(Comparator.comparingInt(Product::price));
        byPrice.add(new Product("trà", 30));
        byPrice.add(new Product("cà phê", 30));
        System.out.println("TreeSet coi bằng nhau là trùng: " + byPrice.size());

        try {
            new TreeSet<Object>().add(new Object());
        } catch (ClassCastException error) {
            System.out.println("không biết so sánh: " + error.getClass().getSimpleName());
        }
    }
}
