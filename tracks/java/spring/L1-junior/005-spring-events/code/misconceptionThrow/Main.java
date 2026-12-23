package misconceptionThrow;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;
import org.springframework.core.annotation.Order;

record Paid(String id) {}

class Mailing {
    @EventListener
    @Order(1)
    void send(Paid event) {
        throw new IllegalStateException("máy chủ mail lỗi");
    }
}

class Stock {
    @EventListener
    @Order(2)
    void release(Paid event) {
        System.out.println("xuất kho");
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Mailing.class, Stock.class)) {
            try {
                context.publishEvent(new Paid("DH-1"));
            } catch (IllegalStateException error) {
                System.out.println("người phát nhận lỗi: " + error.getMessage());
            }
        }
    }
}
