import java.util.ArrayList;
import java.util.List;
import java.util.Random;

final class LogData {
    private LogData() {}

    static List<String> lines(int count, long seed) {
        Random random = new Random(seed);
        List<String> lines = new ArrayList<>();
        for (int n = 0; n < count; n++) {
            lines.add("2026-01-01T10:00:00 user" + random.nextInt(count / 4) + " /page/" + random.nextInt(150)
                    + " " + random.nextInt(900));
        }
        return lines;
    }
}
