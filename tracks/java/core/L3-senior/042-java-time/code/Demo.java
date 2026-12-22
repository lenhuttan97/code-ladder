import java.time.DayOfWeek;
import java.time.Duration;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.Period;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;
import java.time.temporal.TemporalAdjusters;

public class Demo {
    public static void main(String[] args) {
        LocalDate order = LocalDate.of(2026, 1, 31);
        System.out.println(order.plusMonths(1) + " " + order.plusDays(30));
        System.out.println(ChronoUnit.DAYS.between(order, LocalDate.of(2026, 12, 25)) + " days");
        System.out.println(Period.between(LocalDate.of(1998, 5, 20), order).getYears() + " years old");
        System.out.println(order.with(TemporalAdjusters.next(DayOfWeek.MONDAY)));

        DateTimeFormatter vietnamese = DateTimeFormatter.ofPattern("dd/MM/uuuu HH:mm");
        LocalDateTime meeting = LocalDateTime.parse("25/12/2026 14:30", vietnamese);
        System.out.println(meeting + " -> " + meeting.format(vietnamese));

        ZonedDateTime hanoi = meeting.atZone(ZoneId.of("Asia/Ho_Chi_Minh"));
        System.out.println("Hanoi  " + hanoi);
        System.out.println("London " + hanoi.withZoneSameInstant(ZoneId.of("Europe/London")));
        System.out.println("UTC    " + hanoi.toInstant());
        System.out.println(Duration.between(meeting, meeting.plusMinutes(95)));
    }
}
