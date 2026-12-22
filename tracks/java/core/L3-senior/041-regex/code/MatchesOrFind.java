import java.util.regex.Pattern;

public class MatchesOrFind {
    public static void main(String[] args) {
        Pattern digits = Pattern.compile("\\d{10}");
        for (String text : new String[] {"0901234567", "call 0901234567 now", "09012345678"}) {
            System.out.println(text + ": matches=" + digits.matcher(text).matches() + ", find=" + digits.matcher(text).find());
        }
    }
}
