package youDo2;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.condition.ConditionalOnMissingBean;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

interface Payment {
    String name();
}

@Configuration
class PaymentConfig {
    @Bean
    Payment cardPayment() {
        return () -> "thẻ";
    }

    @Bean
    @ConditionalOnMissingBean(Payment.class)
    Payment cashPayment() {
        return () -> "tiền mặt";
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, "--server.port=0")) {
            System.out.println("thanh toán: " + context.getBean(Payment.class).name());
        }
    }
}
