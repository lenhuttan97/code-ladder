import java.util.List;

public class SummarizerTest {
    public static void main(String[] args) {
        for (int seed = 0; seed < 5; seed++) {
            List<String> lines = LogData.lines(500, seed);
            Summary expected = new SlowSummarizer().summarize(lines);
            assert new SetSummarizer().summarize(lines).equals(expected);
            assert new SplitSummarizer().summarize(lines).equals(expected);
        }
        List<String> many = LogData.lines(10_000, 1);
        assert Measure.bestMillis(new SlowSummarizer(), many, 5) > 3 * Measure.bestMillis(new SplitSummarizer(), many, 5);
        System.out.println("ok");
    }
}
