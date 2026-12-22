import java.util.Map;

record Summary(int users, Map<String, PageStats> pages) {
    record PageStats(int hits, int slowest) {
        PageStats add(int millis) {
            return new PageStats(hits + 1, Math.max(slowest, millis));
        }
    }
}
