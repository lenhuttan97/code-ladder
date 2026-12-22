public class MaxOfThree {
    public static void main(String[] args) {
        System.out.println(max(3, 9, 5));
    }

    static int max(int a, int b) {
        if (a > b) {
            return a;
        }
        return b;
    }

    static int max(int a, int b, int c) {
        return max(max(a, b), c);
    }
}
