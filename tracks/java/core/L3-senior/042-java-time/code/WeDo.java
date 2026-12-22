import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.time.ZoneOffset;

public class WeDo {
    record Session(Instant createdAt, Duration lifetime) {
        boolean isExpired(Clock clock) {
            return !Instant.now(clock).isBefore(createdAt.plus(lifetime));
        }
    }

    public static void main(String[] args) {
        Instant start = Instant.parse("2026-12-01T09:00:00Z");
        Session session = new Session(start, Duration.ofMinutes(30));
        for (int minutes : new int[] {0, 29, 30}) {
            Clock clock = Clock.fixed(start.plus(Duration.ofMinutes(minutes)), ZoneOffset.UTC);
            System.out.println(minutes + " min: expired " + session.isExpired(clock));
        }
    }
}
