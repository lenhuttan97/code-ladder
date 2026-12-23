package brokenMissingBean;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Bean;

interface Mailer {}

@SpringBootApplication
class Application {
    @Bean
    @ConditionalOnProperty("shop.mail.host")
    Mailer mailer() {
        return new Mailer() {};
    }

    @Bean
    String signup(Mailer mailer) {
        return "signup";
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, "--server.port=0")) {
            System.out.println("không tới được đây");
        } catch (RuntimeException error) {
            Throwable cause = error;
            while (cause.getCause() != null) {
                cause = cause.getCause();
            }
            System.out.println(cause.getClass().getSimpleName());
            System.out.println(cause.getMessage().split(": expected")[0]);
            System.exit(1);
        }
    }
}
