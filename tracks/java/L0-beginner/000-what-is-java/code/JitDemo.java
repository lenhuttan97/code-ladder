public class JitDemo {
    static long sumOfSquares(int n) {
        long total = 0;
        for (int i = 0; i < n; i++) {
            total += (long) i * i % 7;
        }
        return total;
    }

    public static void main(String[] args) {
        long start = System.nanoTime();
        long result = 0;
        for (int round = 0; round < 50; round++) {
            result = sumOfSquares(2_000_000);
        }
        long ms = (System.nanoTime() - start) / 1_000_000;
        System.out.println("result=" + result);
        System.out.println("time_ms=" + ms);
    }
}
