public class NaiveTiming {
    static double slowSqrtSum(int count) {
        double sum = 0;
        for (int n = 1; n <= count; n++) {
            sum += Math.sqrt(n);
        }
        return sum;
    }

    static long nanos(int count) {
        long start = System.nanoTime();
        double result = slowSqrtSum(count);
        long elapsed = System.nanoTime() - start;
        if (result < 0) {
            throw new AssertionError();
        }
        return elapsed;
    }

    public static void main(String[] args) {
        long first = nanos(1_000);
        long best = Long.MAX_VALUE;
        for (int round = 0; round < 20_000; round++) {
            best = Math.min(best, nanos(1_000));
        }
        System.out.println("the first call is slower than the best call: " + (first > 2 * best));
    }
}
