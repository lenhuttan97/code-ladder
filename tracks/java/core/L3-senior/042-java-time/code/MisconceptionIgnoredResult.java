import java.time.LocalDate;

public class MisconceptionIgnoredResult {
    public static void main(String[] args) {
        LocalDate due = LocalDate.of(2026, 12, 1);
        due.plusDays(7);
        System.out.println(due);
        due = due.plusDays(7);
        System.out.println(due);
    }
}
