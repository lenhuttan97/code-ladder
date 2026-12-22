public class BrokenMissingCase {
    sealed interface Shape permits Circle, Square, Triangle {}

    record Circle(double radius) implements Shape {}

    record Square(double side) implements Shape {}

    record Triangle(double base, double height) implements Shape {}

    static double area(Shape shape) {
        return switch (shape) {
            case Circle(double radius) -> Math.PI * radius * radius;
            case Square(double side) -> side * side;
        };
    }
}
