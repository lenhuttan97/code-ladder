package weDo;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;

interface ShopEvent {
    String describe();
}

record Paid(String id) implements ShopEvent {
    public String describe() {
        return "đã trả " + id;
    }
}

record Cancelled(String id) implements ShopEvent {
    public String describe() {
        return "đã hủy " + id;
    }
}

class AuditLog {
    @EventListener
    void record(ShopEvent event) {
        System.out.println("nhật ký: " + event.describe());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AuditLog.class)) {
            context.publishEvent(new Paid("DH-1"));
            context.publishEvent(new Cancelled("DH-2"));
        }
    }
}
