package demo;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

interface Notifier {
    void send(String message);
}

class EmailNotifier implements Notifier {
    public void send(String message) {
        System.out.println("email: " + message);
    }
}

class OrderService {
    private final Notifier notifier;

    OrderService(Notifier notifier) {
        this.notifier = notifier;
    }

    void place(String item) {
        notifier.send("đã đặt " + item);
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(EmailNotifier.class, OrderService.class)) {
            OrderService orders = context.getBean(OrderService.class);
            orders.place("sách");
            System.out.println("cùng một đối tượng: " + (orders == context.getBean(OrderService.class)));
        }
    }
}
