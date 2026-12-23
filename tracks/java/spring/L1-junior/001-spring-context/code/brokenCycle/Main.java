package brokenCycle;

import org.springframework.beans.BeansException;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

class OrderService {
    OrderService(StockService stock) {}
}

class StockService {
    StockService(OrderService orders) {}
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(OrderService.class, StockService.class)) {
            System.out.println("không tới được đây");
        } catch (BeansException error) {
            System.out.println(error.getClass().getSimpleName());
            System.out.println("nguyên nhân: " + error.getMostSpecificCause().getClass().getSimpleName());
            System.exit(1);
        }
    }
}
