package youDo3;

import java.util.List;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.core.env.Environment;

public class Main {
    static List<String> missing(Environment env, String... keys) {
        return java.util.Arrays.stream(keys).filter(key -> !env.containsProperty(key)).toList();
    }

    public static void main(String[] args) {
        System.setProperty("shop.url", "http://localhost");
        try (var context = new AnnotationConfigApplicationContext()) {
            context.refresh();
            System.out.println("thiếu: " + missing(context.getEnvironment(), "shop.url", "shop.key", "shop.region"));
        }
    }
}
