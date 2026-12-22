public class Main {
    public static void main(String[] args) {
        Point a = new Point();
        a.x = 1;
        Point b = a;
        b.x = 9;
        System.out.println(a.x);
        System.out.println(a == b);
    }
}

class Point {
    int x;
}
