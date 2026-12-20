public class Factorial {
    public static void main(String[] args) {
        int n = 5;
        long fact = 1;
        for (int i = 2; i <= n; i++) {
            fact = fact * i;
        }
        System.out.println("Giai thua cua " + n + " la " + fact);
    }
}
