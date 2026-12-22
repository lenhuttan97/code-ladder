import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.time.format.ResolverStyle;
import java.util.Locale;

public class MisconceptionWeekYear {
    public static void main(String[] args) {
        LocalDate lastDays = LocalDate.of(2026, 12, 28);
        System.out.println(lastDays.format(DateTimeFormatter.ofPattern("YYYY-MM-dd", Locale.US)));
        System.out.println(lastDays.format(DateTimeFormatter.ofPattern("uuuu-MM-dd", Locale.US)));

        DateTimeFormatter smart = DateTimeFormatter.ofPattern("dd/MM/uuuu");
        System.out.println(LocalDate.parse("31/02/2026", smart));
        try {
            LocalDate.parse("31/02/2026", smart.withResolverStyle(ResolverStyle.STRICT));
        } catch (DateTimeParseException error) {
            System.out.println(error.getMessage());
        }
    }
}
