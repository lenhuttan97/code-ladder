package youDo1;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;

record OrderPlaced(String id, long total) {}

class FraudCheck {
    @EventListener(condition = "#event.total() > 1000000")
    void review(OrderPlaced event) {
        System.out.println("cần duyệt: " + event.id());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(FraudCheck.class)) {
            context.publishEvent(new OrderPlaced("DH-1", 90_000));
            context.publishEvent(new OrderPlaced("DH-2", 5_000_000));
        }
    }
}
