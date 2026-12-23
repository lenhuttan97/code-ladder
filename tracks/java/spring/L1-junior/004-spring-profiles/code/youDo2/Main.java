// Run with: java -Dshop.retries=5
package youDo2;

import java.util.Map;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.core.env.MapPropertySource;

public class Main {
    public static void main(String[] args) {
        var context = new AnnotationConfigApplicationContext();
        context.getEnvironment().getPropertySources()
                .addLast(new MapPropertySource("defaults", Map.of("shop.retries", "3", "shop.timeout", "10")));
        context.refresh();
        System.out.println("retries: " + context.getEnvironment().getProperty("shop.retries"));
        System.out.println("timeout: " + context.getEnvironment().getProperty("shop.timeout"));
        context.close();
    }
}
