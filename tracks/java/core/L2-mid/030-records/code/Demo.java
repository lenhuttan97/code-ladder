import java.util.Objects;
import java.util.Set;

public class Demo {
    static final class ProductClass {
        private final String name;
        private final int price;

        ProductClass(String name, int price) {
            this.name = name;
            this.price = price;
        }

        String name() {
            return name;
        }

        int price() {
            return price;
        }

        @Override
        public boolean equals(Object other) {
            return other instanceof ProductClass that && price == that.price && Objects.equals(name, that.name);
        }

        @Override
        public int hashCode() {
            return Objects.hash(name, price);
        }

        @Override
        public String toString() {
            return "ProductClass[name=" + name + ", price=" + price + "]";
        }
    }

    record Product(String name, int price) {}

    public static void main(String[] args) {
        System.out.println(new ProductClass("trà", 30));
        Product tea = new Product("trà", 30);
        System.out.println(tea + " " + tea.name() + " " + tea.price());
        System.out.println("bằng nhau: " + tea.equals(new Product("trà", 30)));
        System.out.println("tìm được trong Set: " + Set.of(tea).contains(new Product("trà", 30)));
    }
}
