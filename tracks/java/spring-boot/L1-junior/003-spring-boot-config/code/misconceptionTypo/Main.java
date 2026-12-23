package misconceptionTypo;

import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@ConfigurationProperties("shop")
record ShopProperties(int pageSize) {}

@SpringBootApplication
@EnableConfigurationProperties(ShopProperties.class)
class Application {}

public class Main {
    public static void main(String[] args) {
        try (var context = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE).run(args)) {
            System.out.println(context.getBean(ShopProperties.class));
        }
    }
}
