package invoice;

import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Reads lines like "2 x Bút bi @ 5.000". */
final class OrderParser {
    private static final Pattern LINE =
            Pattern.compile("(?<quantity>\\d{1,4})\\s*x\\s*(?<product>.+?)\\s*@\\s*(?<price>\\d{1,3}(?:\\.\\d{3})*)");

    List<InvoiceLine> parse(String text) {
        return text.lines().filter(line -> !line.isBlank()).map(this::parseLine).toList();
    }

    private InvoiceLine parseLine(String line) {
        Matcher matcher = LINE.matcher(line.strip());
        if (!matcher.matches()) {
            throw new IllegalArgumentException("cannot read: '" + line.strip() + "'");
        }
        long price = Long.parseLong(matcher.group("price").replace(".", ""));
        return new InvoiceLine(matcher.group("product"), Integer.parseInt(matcher.group("quantity")), price);
    }
}
