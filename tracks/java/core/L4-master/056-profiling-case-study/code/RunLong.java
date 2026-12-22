import java.util.List;

/** Keeps one version busy, so that a profiler has something to look at. */
public class RunLong {
    public static void main(String[] args) {
        LogSummarizer version = switch (args[0]) {
            case "slow" -> new SlowSummarizer();
            case "set" -> new SetSummarizer();
            default -> new SplitSummarizer();
        };
        List<String> lines = LogData.lines(20_000, 1);
        long end = System.nanoTime() + 5_000_000_000L;
        int rounds = 0;
        while (System.nanoTime() < end) {
            rounds += version.summarize(lines).users() > 0 ? 1 : 0;
        }
        System.out.println(rounds + " rounds");
    }
}
