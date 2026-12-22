import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;

/** Step 1: a set of users instead of a list. */
class SetSummarizer implements LogSummarizer {
    @Override
    public Summary summarize(List<String> lines) {
        Set<String> users = new HashSet<>();
        Map<String, Summary.PageStats> pages = new TreeMap<>();
        for (String line : lines) {
            users.add(line.replaceAll("^\\S+ (\\S+) .*$", "$1"));
            String page = line.replaceAll("^\\S+ \\S+ (\\S+) .*$", "$1");
            int millis = Integer.parseInt(line.replaceAll("^.* (\\d+)$", "$1"));
            pages.put(page, pages.getOrDefault(page, new Summary.PageStats(0, 0)).add(millis));
        }
        return new Summary(users.size(), pages);
    }
}
