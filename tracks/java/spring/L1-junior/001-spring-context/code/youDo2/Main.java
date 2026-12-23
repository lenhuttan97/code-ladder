package youDo2;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Primary;

interface Notifier {
    String channel();
}

class EmailNotifier implements Notifier {
    public String channel() {
        return "email";
    }
}

@Primary
class SmsNotifier implements Notifier {
    public String channel() {
        return "sms";
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(EmailNotifier.class, SmsNotifier.class)) {
            System.out.println("mặc định: " + context.getBean(Notifier.class).channel());
            System.out.println("số bean Notifier: " + context.getBeansOfType(Notifier.class).size());
        }
    }
}
