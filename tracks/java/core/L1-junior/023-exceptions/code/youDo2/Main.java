public class Main {
    public static void main(String[] args) {
        f(2);
        f(0);
    }

    static void f(int n) {
        try {
            System.out.println("A");
            int result = 10 / n;
        } catch (ArithmeticException e) {
            System.out.println("B");
        } finally {
            System.out.println("C");
        }
    }
}
