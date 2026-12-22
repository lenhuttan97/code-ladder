import java.time.DayOfWeek;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.ZoneId;
import java.util.EnumSet;
import java.util.List;
import java.util.Set;
import java.util.stream.Stream;

public class YouDo {
    private static final Set<DayOfWeek> WEEKEND = EnumSet.of(DayOfWeek.SATURDAY, DayOfWeek.SUNDAY);

    /** Exercise 1: skip weekends and holidays. */
    static LocalDate addWorkingDays(LocalDate from, int days, Set<LocalDate> holidays) {
        LocalDate date = from;
        for (int left = days; left > 0; ) {
            date = date.plusDays(1);
            if (!WEEKEND.contains(date.getDayOfWeek()) && !holidays.contains(date)) {
                left--;
            }
        }
        return date;
    }

    /** Exercise 2: always count from the first date, or 31 Jan drifts to the 28th for ever. */
    static List<LocalDate> monthly(LocalDate first, int count) {
        return Stream.iterate(0, i -> i + 1).limit(count).map(first::plusMonths).toList();
    }

    /** Exercise 3: the start of "today" depends on where the shop is. */
    static Instant startOfDay(Instant now, ZoneId zone) {
        return now.atZone(zone).toLocalDate().atTime(LocalTime.MIN).atZone(zone).toInstant();
    }

    public static void main(String[] args) {
        LocalDate thursday = LocalDate.of(2026, 12, 24);
        System.out.println(addWorkingDays(thursday, 2, Set.of(LocalDate.of(2026, 12, 25))));
        System.out.println(monthly(LocalDate.of(2026, 1, 31), 4));
        Instant now = Instant.parse("2026-12-01T18:00:00Z");
        System.out.println(startOfDay(now, ZoneId.of("Asia/Ho_Chi_Minh")) + " " + startOfDay(now, ZoneId.of("UTC")));
    }
}
