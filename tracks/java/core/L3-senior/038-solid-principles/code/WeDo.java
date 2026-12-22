import java.time.Clock;
import java.time.Instant;
import java.time.LocalTime;
import java.time.ZoneOffset;

public class WeDo {
    static class Greeter {
        private final Clock clock;

        Greeter(Clock clock) {
            this.clock = clock;
        }

        String greet(String name) {
            boolean morning = LocalTime.now(clock).isBefore(LocalTime.NOON);
            return (morning ? "Chào buổi sáng, " : "Xin chào, ") + name;
        }
    }

    public static void main(String[] args) {
        Clock eight = Clock.fixed(Instant.parse("2026-12-01T08:00:00Z"), ZoneOffset.UTC);
        Clock fifteen = Clock.fixed(Instant.parse("2026-12-01T15:00:00Z"), ZoneOffset.UTC);
        System.out.println(new Greeter(eight).greet("Lan"));
        System.out.println(new Greeter(fifteen).greet("Lan"));
    }
}
