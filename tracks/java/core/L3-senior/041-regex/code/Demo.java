import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class Demo {
    private static final Pattern LOG_LINE =
            Pattern.compile("(?<date>\\d{4}-\\d{2}-\\d{2}) (?<level>INFO|WARN|ERROR) (?<text>.+)");

    public static void main(String[] args) {
        Matcher line = LOG_LINE.matcher("2026-12-01 ERROR payment failed for order 42");
        if (line.matches()) {
            System.out.println(line.group("level") + " | " + line.group("text"));
        }

        Matcher numbers = Pattern.compile("\\d+").matcher("order 42, 3 items");
        while (numbers.find()) {
            System.out.println(numbers.group() + " at " + numbers.start());
        }

        System.out.println("0901 234 567".replaceAll("\\s+", ""));
        System.out.println("2026-12-01".replaceAll("(\\d+)-(\\d+)-(\\d+)", "$3/$2/$1"));
    }
}
