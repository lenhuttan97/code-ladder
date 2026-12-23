package youDo2;

import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@ConfigurationProperties("page")
record PageProperties(int size) {
    PageProperties {
        if (size < 1 || size > 100) {
            throw new IllegalArgumentException("page.size must be between 1 and 100, got " + size);
        }
    }
}

@SpringBootApplication
@EnableConfigurationProperties(PageProperties.class)
class Application {}

public class Main {
    public static void main(String[] args) {
        var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE);
        for (String size : new String[] {"20", "500"}) {
            try (var context = builder.run("--page.size=" + size)) {
                System.out.println("page.size=" + context.getBean(PageProperties.class).size());
            } catch (RuntimeException error) {
                Throwable cause = error;
                while (cause.getCause() != null) {
                    cause = cause.getCause();
                }
                System.out.println("rejected: " + cause.getMessage());
            }
            builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE);
        }
    }
}
