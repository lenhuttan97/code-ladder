package brokenBadNumber;

import java.util.Map;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.core.env.MapPropertySource;

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.getEnvironment().getPropertySources()
                    .addFirst(new MapPropertySource("test", Map.of("shop.page-size", "hai mươi")));
            context.refresh();
            context.getEnvironment().getProperty("shop.page-size", Integer.class);
        } catch (RuntimeException error) {
            System.out.println(error.getClass().getSimpleName());
            System.exit(1);
        }
    }
}
