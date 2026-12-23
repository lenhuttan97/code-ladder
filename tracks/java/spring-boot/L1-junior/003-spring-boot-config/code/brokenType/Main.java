package brokenType;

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
            System.out.println("không tới được đây");
        } catch (RuntimeException error) {
            System.out.println(error.getMessage().replaceAll("^(.*?to )\\S+\\.(\\w+)$", "$1$2"));
            Throwable cause = error;
            while (cause.getCause() != null) {
                cause = cause.getCause();
            }
            System.out.println(cause.getClass().getSimpleName() + ": " + cause.getMessage());
            System.exit(1);
        }
    }
}
