package demo;

import org.springframework.context.ApplicationEventPublisher;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;
import org.springframework.core.annotation.Order;

record OrderPlaced(String id, long total) {}

class OrderService {
    private final ApplicationEventPublisher events;

    OrderService(ApplicationEventPublisher events) {
        this.events = events;
    }

    void place(String id, long total) {
        System.out.println("lưu đơn " + id);
        events.publishEvent(new OrderPlaced(id, total));
        System.out.println("publishEvent đã trả về");
    }
}

class Mailing {
    @EventListener
    @Order(2)
    void sendMail(OrderPlaced event) {
        System.out.println("  gửi mail cho đơn " + event.id() + " trên luồng " + Thread.currentThread().getName());
    }
}

class Stock {
    @EventListener
    @Order(1)
    void reserve(OrderPlaced event) {
        System.out.println("  giữ hàng cho đơn " + event.id());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(OrderService.class, Mailing.class, Stock.class)) {
            context.getBean(OrderService.class).place("DH-1", 90_000);
        }
    }
}
