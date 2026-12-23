package youDo1;

import java.util.Set;

public class Main {
    static boolean secret(String key) {
        return Set.of("password", "secret", "token", "key").stream().anyMatch(key.toLowerCase()::endsWith);
    }

    static String shown(String key, String value) {
        return secret(key) ? "***" : value;
    }

    public static void main(String[] args) {
        System.out.println("shop.api-key = " + shown("shop.api-key", "abc123"));
        System.out.println("shop.page-size = " + shown("shop.page-size", "20"));
    }
}
