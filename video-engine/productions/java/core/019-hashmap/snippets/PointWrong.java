class Point {
    int x, y;
    Point(int x, int y) {
        this.x = x; this.y = y;
    }
}
map.put(new Point(1, 2), "A");
map.get(new Point(1, 2)); // null
