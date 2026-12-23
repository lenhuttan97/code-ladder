// Run with: java -Dspring.profiles.active=prod -Dshop.page-size=50
package demo;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;
import org.springframework.context.annotation.PropertySource;
import org.springframework.core.env.Environment;

interface Mailer {
    String describe();
}

@Profile("dev")
class ConsoleMailer implements Mailer {
    public String describe() {
        return "in ra màn hình";
    }
}

@Profile("prod")
class SmtpMailer implements Mailer {
    public String describe() {
        return "gửi qua SMTP";
    }
}

@Configuration
@PropertySource(value = "classpath:demo/app.properties", encoding = "UTF-8")
class AppConfig {}

public class Main {
    public static void main(String[] args) {
        try (var context =
                new AnnotationConfigApplicationContext(AppConfig.class, ConsoleMailer.class, SmtpMailer.class)) {
            Environment env = context.getEnvironment();
            System.out.println("profile: " + String.join(",", env.getActiveProfiles()));
            System.out.println("mailer: " + context.getBean(Mailer.class).describe());
            System.out.println("shop.name: " + env.getProperty("shop.name"));
            System.out.println("shop.page-size: " + env.getProperty("shop.page-size", Integer.class));
            System.out.println("shop.currency: " + env.getProperty("shop.currency", "VND"));
        }
    }
}
