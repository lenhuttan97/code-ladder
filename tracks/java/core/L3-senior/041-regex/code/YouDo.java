import java.util.List;
import java.util.regex.MatchResult;
import java.util.regex.Pattern;

public class YouDo {
    private static final Pattern HASHTAG = Pattern.compile("#([\\p{L}\\d_]+)");
    private static final Pattern CARD = Pattern.compile("\\b(\\d{4})[ -]?\\d{4}[ -]?\\d{4}[ -]?(\\d{4})\\b");
    private static final Pattern PLACEHOLDER = Pattern.compile("\\{(\\w+)}");

    static List<String> hashtags(String text) {
        return HASHTAG.matcher(text).results().map(result -> result.group(1)).toList();
    }

    static String hideCards(String text) {
        return CARD.matcher(text).replaceAll("$1 **** **** $2");
    }

    static String fill(String template, java.util.Map<String, String> values) {
        return PLACEHOLDER.matcher(template).replaceAll((MatchResult found) ->
                java.util.regex.Matcher.quoteReplacement(values.getOrDefault(found.group(1), found.group())));
    }

    public static void main(String[] args) {
        System.out.println(hashtags("Học #java và #LậpTrình mỗi ngày # "));
        System.out.println(hideCards("Thẻ 4111 1111 1111 1234, mã 12345678901234567"));
        System.out.println(fill("Chào {name}, bạn nợ {amount} {unit}", java.util.Map.of("name", "Lan", "amount", "$5")));
    }
}
