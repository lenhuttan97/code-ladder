import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

/** Version 0: correct and slow. */
class SlowSummarizer implements LogSummarizer {
    @Override
    public Summary summarize(List<String> lines) {
        List<String> users = new ArrayList<>();
        Map<String, Summary.PageStats> pages = new TreeMap<>();
        for (String line : lines) {
            String user = line.replaceAll("^\\S+ (\\S+) .*$", "$1");
            String page = line.replaceAll("^\\S+ \\S+ (\\S+) .*$", "$1");
            int millis = Integer.parseInt(line.replaceAll("^.* (\\d+)$", "$1"));
            if (!users.contains(user)) {
                users.add(user);
            }
            pages.put(page, pages.getOrDefault(page, new Summary.PageStats(0, 0)).add(millis));
        }
        return new Summary(users.size(), pages);
    }
}
