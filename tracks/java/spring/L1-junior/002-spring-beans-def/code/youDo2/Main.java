package youDo2;

import java.time.Duration;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

record RetryPolicy(int attempts, Duration delay) {}

@Configuration
class AppConfig {
    @Bean
    Duration retryWait() {
        return Duration.ofSeconds(2);
    }

    @Bean
    RetryPolicy retryPolicy(Duration retryWait) {
        return new RetryPolicy(3, retryWait);
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            System.out.println(context.getBean(RetryPolicy.class));
        }
    }
}
