import java.util.Optional;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class WeDo {
    private static final Pattern PRICE = Pattern.compile("(?<amount>\\d{1,3}(?:\\.\\d{3})*)\\s?(?:đ|VND)");

    static Optional<Integer> findPrice(String text) {
        Matcher matcher = PRICE.matcher(text);
        if (!matcher.find()) {
            return Optional.empty();
        }
        return Optional.of(Integer.parseInt(matcher.group("amount").replace(".", "")));
    }

    public static void main(String[] args) {
        System.out.println(findPrice("Giá 1.250.000đ, đã gồm thuế"));
        System.out.println(findPrice("chỉ 500 VND"));
        System.out.println(findPrice("liên hệ"));
    }
}
