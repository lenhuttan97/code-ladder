import java.time.Duration;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;

public class DaylightSaving {
    public static void main(String[] args) {
        ZoneId newYork = ZoneId.of("America/New_York");
        ZonedDateTime saturday = ZonedDateTime.of(LocalDateTime.of(2026, 3, 7, 9, 0), newYork);
        System.out.println("plusDays(1):   " + saturday.plusDays(1));
        System.out.println("plusHours(24): " + saturday.plusHours(24));
        System.out.println("that day has " + Duration.between(
                saturday.plusDays(1).toLocalDate().atStartOfDay(newYork),
                saturday.plusDays(2).toLocalDate().atStartOfDay(newYork)).toHours() + " hours");
        System.out.println("02:30 does not exist: " + LocalDateTime.of(2026, 3, 8, 2, 30).atZone(newYork));
    }
}
