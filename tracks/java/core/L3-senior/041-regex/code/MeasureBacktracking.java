import java.util.regex.Pattern;

public class MeasureBacktracking {
    static double millis(Pattern pattern, String text) {
        long start = System.nanoTime();
        pattern.matcher(text).matches();
        return (System.nanoTime() - start) / 1e6;
    }

    public static void main(String[] args) {
        Pattern slow = Pattern.compile("(.*),(.*),(.*),(.*),(.*);");
        Pattern fast = Pattern.compile("([^,]*),([^,]*),([^,]*),([^,]*),([^,]*);");
        for (int size : new int[] {25, 50, 100}) {
            String text = ",".repeat(size);
            System.out.printf("%3d commas: slow %8.2f ms, fast %.2f ms%n", size, millis(slow, text), millis(fast, text));
        }
    }
}
