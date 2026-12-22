public class Main {
    public static void main(String[] args) {
        Shape shape = new Shape();
        System.out.println(shape);
    }
}

abstract class Shape {
    abstract double area();
}
