package brokenTwoParameters;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;

record Paid(String id) {}

class Mailing {
    @EventListener
    void send(Paid event, String address) {}
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Mailing.class)) {
            System.out.println("không tới được đây");
        } catch (RuntimeException error) {
            Throwable cause = error;
            while (cause.getCause() != null) {
                cause = cause.getCause();
            }
            System.out.println(cause.getClass().getSimpleName() + ": " + cause.getMessage().replaceAll(":? (void )?brokenTwoParameters.*", ""));
            System.exit(1);
        }
    }
}
