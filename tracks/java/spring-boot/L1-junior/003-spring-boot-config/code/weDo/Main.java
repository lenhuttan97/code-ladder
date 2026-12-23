package weDo;

import java.time.Duration;
import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@ConfigurationProperties("mail")
record MailProperties(String host, Retry retry) {
    record Retry(int attempts, Duration delay) {}
}

@SpringBootApplication
@EnableConfigurationProperties(MailProperties.class)
class Application {}

public class Main {
    public static void main(String[] args) {
        try (var context = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE).run(args)) {
            System.out.println(context.getBean(MailProperties.class));
        }
    }
}
