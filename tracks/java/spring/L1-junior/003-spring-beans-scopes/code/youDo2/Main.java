package youDo2;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

class Printer implements AutoCloseable {
    public void close() {
        System.out.println("Printer.close() được gọi");
    }
}

@Configuration
class AppConfig {
    @Bean
    Printer printer() {
        return new Printer();
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            System.out.println("đang chạy");
        }
    }
}
