public class WarmUp {
    static long sumOfDigits(int limit) {
        long sum = 0;
        for (int n = 0; n < limit; n++) {
            for (int rest = n; rest > 0; rest /= 10) {
                sum += rest % 10;
            }
        }
        return sum;
    }

    public static void main(String[] args) {
        long sink = 0;
        for (int round = 1; round <= 200; round++) {
            long start = System.nanoTime();
            sink += sumOfDigits(1_000);
            long micros = (System.nanoTime() - start) / 1_000;
            if (round == 1 || round == 10 || round == 200) {
                System.out.println("round " + round + ": " + micros + " microseconds");
            }
        }
        System.out.println(sink);
    }
}
