package weDo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

record Banner(String text) {}

@Configuration
class BannerConfig {
    @Bean
    @ConditionalOnProperty(name = "shop.banner", havingValue = "true")
    Banner banner() {
        return new Banner("giảm giá");
    }
}

@SpringBootApplication(proxyBeanMethods = false)
class Application {}

public class Main {
    public static void main(String[] args) {
        for (String value : new String[] {"true", "false"}) {
            try (var context = SpringApplication.run(Application.class, "--shop.banner=" + value, "--server.port=0")) {
                System.out.println("shop.banner=" + value + " -> có Banner: " + (context.getBeanNamesForType(Banner.class).length == 1));
            }
        }
    }
}
