package brokenProperty;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.refresh();
            context.getEnvironment().getRequiredProperty("shop.api-key");
        } catch (IllegalStateException error) {
            System.out.println(error.getClass().getSimpleName() + ": " + error.getMessage());
            System.exit(1);
        }
    }
}
