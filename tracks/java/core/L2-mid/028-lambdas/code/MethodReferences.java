import java.util.List;
import java.util.function.Function;

public class MethodReferences {
    record Product(String name) {
        static Product parse(String text) {
            return new Product(text.trim());
        }
    }

    static <T, R> List<R> map(List<T> items, Function<T, R> change) {
        return items.stream().map(change).toList();
    }

    public static void main(String[] args) {
        List<Product> products = map(List.of(" trà ", "bánh"), Product::parse);
        System.out.println(map(products, Product::name));
        System.out.println(map(List.of("cam", "ổi"), Product::new));
        String prefix = "Món: ";
        System.out.println(map(List.of("cam", "ổi"), prefix::concat));
    }
}
