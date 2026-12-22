import java.util.ArrayList;
import java.util.List;
import java.util.function.Predicate;

public class WeDo {
    record Product(String name, int price, int stock) {}

    static List<Product> filter(List<Product> products, Predicate<Product> rule) {
        List<Product> result = new ArrayList<>();
        for (Product product : products) {
            if (rule.test(product)) {
                result.add(product);
            }
        }
        return result;
    }

    public static void main(String[] args) {
        List<Product> products = List.of(new Product("pen", 5, 0), new Product("book", 30, 4), new Product("lamp", 90, 2));
        Predicate<Product> inStock = product -> product.stock() > 0;
        Predicate<Product> cheap = product -> product.price() <= 50;
        System.out.println(filter(products, inStock.and(cheap)));
        System.out.println(filter(products, inStock.negate()));
    }
}
