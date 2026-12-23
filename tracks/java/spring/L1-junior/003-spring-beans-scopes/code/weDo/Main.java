package weDo;

import jakarta.annotation.PostConstruct;
import jakarta.annotation.PreDestroy;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

class Repository {
    @PostConstruct
    void open() {
        System.out.println("repository mở");
    }

    @PreDestroy
    void close() {
        System.out.println("repository đóng");
    }
}

class Service {
    Service(Repository repository) {}

    @PostConstruct
    void start() {
        System.out.println("service bắt đầu");
    }

    @PreDestroy
    void stop() {
        System.out.println("service dừng");
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Service.class, Repository.class)) {
            System.out.println("-- đang chạy --");
        }
    }
}
