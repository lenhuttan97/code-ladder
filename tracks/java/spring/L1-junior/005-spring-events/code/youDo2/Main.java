package youDo2;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;

record Paid(String id) {}

record ReceiptRequested(String id) {}

class Billing {
    @EventListener
    ReceiptRequested onPaid(Paid event) {
        return new ReceiptRequested(event.id());
    }
}

class Printer {
    @EventListener
    void print(ReceiptRequested event) {
        System.out.println("in biên lai " + event.id());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Billing.class, Printer.class)) {
            context.publishEvent(new Paid("DH-7"));
        }
    }
}
