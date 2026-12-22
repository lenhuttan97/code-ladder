import java.util.List;

public class Substitution {
    static class Rectangle {
        protected int width;
        protected int height;

        void setWidth(int width) { this.width = width; }
        void setHeight(int height) { this.height = height; }
        int area() { return width * height; }
    }

    static class Square extends Rectangle {
        @Override void setWidth(int width) { this.width = width; this.height = width; }
        @Override void setHeight(int height) { this.width = height; this.height = height; }
    }

    interface Shape { int area(); }
    record Box(int width, int height) implements Shape { public int area() { return width * height; } }
    record Tile(int side) implements Shape { public int area() { return side * side; } }

    static int stretch(Rectangle rectangle) {
        rectangle.setWidth(5);
        rectangle.setHeight(4);
        return rectangle.area();
    }

    public static void main(String[] args) {
        System.out.println("Rectangle: " + stretch(new Rectangle()) + ", Square: " + stretch(new Square()));
        for (Shape shape : List.of(new Box(5, 4), new Tile(4))) {
            System.out.println(shape + " " + shape.area());
        }
    }
}
