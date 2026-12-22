import java.util.ArrayList;
import java.util.List;

public class YouDo {
    record Email(String value) {
        Email {
            value = value.strip().toLowerCase();
            if (!value.matches("[^@\\s]+@[^@\\s]+\\.[^@\\s]+")) {
                throw new IllegalArgumentException("email không hợp lệ: " + value);
            }
        }
    }

    record Order(String customer, List<String> items) {
        Order {
            items = List.copyOf(items);
        }

        Order add(String item) {
            List<String> more = new ArrayList<>(items);
            more.add(item);
            return new Order(customer, more);
        }
    }

    interface Shape {
        double area();
    }

    record Circle(double radius) implements Shape {
        public double area() {
            return Math.PI * radius * radius;
        }
    }

    record Square(double side) implements Shape {
        public double area() {
            return side * side;
        }
    }

    public static void main(String[] args) {
        System.out.println(new Email("  Lan@Example.com ").equals(new Email("lan@example.com")));
        List<String> source = new ArrayList<>(List.of("trà"));
        Order order = new Order("Lan", source);
        source.add("chen ngang");
        System.out.println(order + " -> " + order.add("bánh").items());
        for (Shape shape : List.of(new Circle(1), new Square(2))) {
            System.out.printf("%.2f%n", shape.area());
        }
    }
}
