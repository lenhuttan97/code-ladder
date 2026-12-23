package youDo3;

import java.util.ArrayList;
import java.util.List;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

interface Notifier {
    void send(String message);
}

class RecordingNotifier implements Notifier {
    final List<String> sent = new ArrayList<>();

    public void send(String message) {
        sent.add(message);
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
        try (var context = new AnnotationConfigApplicationContext(RecordingNotifier.class, OrderService.class)) {
            context.getBean(OrderService.class).place("bút");
            System.out.println("đã ghi: " + context.getBean(RecordingNotifier.class).sent);
        }
    }
}
