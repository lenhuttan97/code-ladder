package demo;

import java.time.Duration;
import java.util.List;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@ConfigurationProperties("shop")
record ShopProperties(String name, int pageSize, Duration timeout, List<String> channels) {}

@SpringBootApplication
@EnableConfigurationProperties(ShopProperties.class)
class Application {}

public class Main {
    static void show(String... args) {
        var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE);
        try (var context = builder.run(args)) {
            System.out.println(context.getBean(ShopProperties.class));
        }
    }

    public static void main(String[] args) {
        show();
        show("--spring.profiles.active=prod");
        show("--spring.profiles.active=prod", "--shop.page-size=5");
    }
}
