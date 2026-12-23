package youDo2;

import java.util.List;
import java.util.Map;
import java.util.function.Function;

public class Main {
    static List<String> invalid(Map<String, String> values, Map<String, Function<String, Boolean>> rules) {
        return rules.entrySet().stream()
                .filter(rule -> !values.containsKey(rule.getKey()) || !rule.getValue().apply(values.get(rule.getKey())))
                .map(Map.Entry::getKey)
                .sorted()
                .toList();
    }

    public static void main(String[] args) {
        Map<String, Function<String, Boolean>> rules = Map.of(
                "shop.page-size", v -> v.matches("[1-9]\\d*"),
                "shop.mailer", v -> v.equals("smtp") || v.equals("console"),
                "shop.url", v -> v.startsWith("https://"));
        System.out.println("sai hoặc thiếu: " + invalid(Map.of("shop.page-size", "0", "shop.mailer", "smtp"), rules));
    }
}
