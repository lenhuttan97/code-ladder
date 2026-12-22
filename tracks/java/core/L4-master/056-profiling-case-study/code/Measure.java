import java.util.List;

public class Measure {
    static double bestMillis(LogSummarizer summarizer, List<String> lines, int rounds) {
        long best = Long.MAX_VALUE;
        int users = 0;
        for (int round = 0; round < rounds; round++) {
            long start = System.nanoTime();
            users += summarizer.summarize(lines).users();
            best = Math.min(best, System.nanoTime() - start);
        }
        if (users == 0) {
            throw new AssertionError("nothing was measured");
        }
        return best / 1e6;
    }

    public static void main(String[] args) {
        List<String> lines = LogData.lines(20_000, 1);
        double base = bestMillis(new SlowSummarizer(), lines, 10);
        for (LogSummarizer version : List.of(new SlowSummarizer(), new SetSummarizer(), new SplitSummarizer())) {
            double millis = bestMillis(version, lines, 10);
            System.out.printf("%-18s %7.1f ms %6.1fx%n", version.getClass().getSimpleName(), millis, base / millis);
        }
    }
}
