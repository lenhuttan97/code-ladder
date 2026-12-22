import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class BrokenSort {
    record Product(String name, int price) {}

    public static void main(String[] args) {
        List<Product> products = new ArrayList<>(List.of(new Product("trà", 30)));
        Collections.sort(products);
    }
}
