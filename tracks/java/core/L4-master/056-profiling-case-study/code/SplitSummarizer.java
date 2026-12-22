import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;

/** Step 2: also one split instead of three regular expressions per line. */
class SplitSummarizer implements LogSummarizer {
    @Override
    public Summary summarize(List<String> lines) {
        Set<String> users = new HashSet<>();
        Map<String, Summary.PageStats> pages = new TreeMap<>();
        for (String line : lines) {
            String[] fields = line.split(" ", 4);
            users.add(fields[1]);
            int millis = Integer.parseInt(fields[3]);
            pages.put(fields[2], pages.getOrDefault(fields[2], new Summary.PageStats(0, 0)).add(millis));
        }
        return new Summary(users.size(), pages);
    }
}
