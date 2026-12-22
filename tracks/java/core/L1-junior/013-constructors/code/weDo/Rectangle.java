class Rectangle {
    int width;
    int height;

    Rectangle(int width, int height) {
        this.width = width;
        this.height = height;
    }

    Rectangle(int side) {
        this(side, side);
    }

    int area() {
        return width * height;
    }
}
