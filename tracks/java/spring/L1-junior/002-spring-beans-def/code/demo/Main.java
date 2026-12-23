package demo;

import java.time.Clock;
import java.time.Instant;
import java.time.ZoneOffset;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;
import org.springframework.stereotype.Repository;
import org.springframework.stereotype.Service;

@Repository
class OrderRepository {
    int count() {
        return 3;
    }
}

@Service
class ReportService {
    private final OrderRepository orders;
    private final Clock clock;

    ReportService(OrderRepository orders, Clock clock) {
        this.orders = orders;
        this.clock = clock;
    }

    String report() {
        return Instant.now(clock) + ": " + orders.count() + " đơn";
    }
}

@Configuration
@ComponentScan
class AppConfig {
    @Bean
    Clock clock() {
        return Clock.fixed(Instant.parse("2026-01-01T00:00:00Z"), ZoneOffset.UTC);
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            System.out.println(context.getBean(ReportService.class).report());
            for (String name : new String[] {"orderRepository", "reportService", "clock"}) {
                System.out.println(name + " -> " + context.getBean(name).getClass().getSimpleName());
            }
        }
    }
}
