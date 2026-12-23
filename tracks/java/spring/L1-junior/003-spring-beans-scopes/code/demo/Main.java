package demo;

import jakarta.annotation.PostConstruct;
import jakarta.annotation.PreDestroy;
import org.springframework.beans.factory.config.ConfigurableBeanFactory;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Scope;

class ConnectionPool {
    ConnectionPool() {
        System.out.println("1. constructor");
    }

    @PostConstruct
    void open() {
        System.out.println("2. @PostConstruct: mở kết nối");
    }

    @PreDestroy
    void close() {
        System.out.println("3. @PreDestroy: đóng kết nối");
    }
}

@Scope(ConfigurableBeanFactory.SCOPE_PROTOTYPE)
class Cart {}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(ConnectionPool.class, Cart.class)) {
            System.out.println("singleton cùng đối tượng: "
                    + (context.getBean(ConnectionPool.class) == context.getBean(ConnectionPool.class)));
            System.out.println("prototype cùng đối tượng: " + (context.getBean(Cart.class) == context.getBean(Cart.class)));
            System.out.println("sắp đóng context");
        }
    }
}
