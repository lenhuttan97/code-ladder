package misconceptionLite;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.stereotype.Component;

class Pool {}

record Holder(Pool pool) {}

@Configuration
class FullConfig {
    @Bean
    Pool pool() {
        return new Pool();
    }

    @Bean
    Holder holder() {
        return new Holder(pool());
    }
}

@Component
class LiteConfig {
    @Bean
    Pool pool() {
        return new Pool();
    }

    @Bean
    Holder holder() {
        return new Holder(pool());
    }
}

public class Main {
    public static void main(String[] args) {
        for (Class<?> config : new Class<?>[] {FullConfig.class, LiteConfig.class}) {
            try (var context = new AnnotationConfigApplicationContext(config)) {
                boolean shared = context.getBean(Holder.class).pool() == context.getBean(Pool.class);
                System.out.println(config.getSimpleName() + ": holder dùng đúng bean pool? " + shared);
            }
        }
    }
}
