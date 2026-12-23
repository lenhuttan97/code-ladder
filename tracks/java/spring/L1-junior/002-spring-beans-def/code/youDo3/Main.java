package youDo3;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.ComponentScan.Filter;
import org.springframework.context.annotation.FilterType;
import org.springframework.stereotype.Component;

interface Sender {
    String name();
}

@Component
class RealSender implements Sender {
    public String name() {
        return "thật";
    }
}

class FakeSender implements Sender {
    public String name() {
        return "giả";
    }
}

@Configuration
@ComponentScan(excludeFilters = @Filter(type = FilterType.ASSIGNABLE_TYPE, classes = RealSender.class))
class TestConfig {
    @Bean
    Sender sender() {
        return new FakeSender();
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(TestConfig.class)) {
            System.out.println("sender " + context.getBean(Sender.class).name());
        }
    }
}
