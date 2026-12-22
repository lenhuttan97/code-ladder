import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class WeDo {
    record Product(String name, int price, int sold) {}

    public static void main(String[] args) {
        List<Product> products = new ArrayList<>(List.of(
                new Product("trà", 30, 5), new Product("bánh", 45, 9), new Product("sữa", 25, 9)));

        products.sort(Comparator.comparingInt(Product::sold).reversed().thenComparingInt(Product::price));
        for (Product product : products) {
            System.out.println(product.name() + " " + product.sold() + " " + product.price());
        }
    }
}
