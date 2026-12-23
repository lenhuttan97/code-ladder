package brokenTwo;

import org.springframework.beans.BeansException;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

interface Notifier {}

class EmailNotifier implements Notifier {}

class SmsNotifier implements Notifier {}

class OrderService {
    OrderService(Notifier notifier) {}
}

public class Main {
    public static void main(String[] args) {
        try (var context =
                new AnnotationConfigApplicationContext(EmailNotifier.class, SmsNotifier.class, OrderService.class)) {
            System.out.println("không tới được đây");
        } catch (BeansException error) {
            System.out.println(error.getClass().getSimpleName());
            System.out.println("nguyên nhân: " + error.getMostSpecificCause().getMessage());
            System.exit(1);
        }
    }
}
