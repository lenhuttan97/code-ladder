package weDo;

import java.util.Locale;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;
import org.springframework.stereotype.Component;

@Component
class Shouter {
    private final Locale locale;

    Shouter(Locale locale) {
        this.locale = locale;
    }

    String shout(String text) {
        return text.toUpperCase(locale);
    }
}

@Configuration
@ComponentScan
class AppConfig {
    @Bean
    Locale locale() {
        return Locale.forLanguageTag("vi-VN");
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            System.out.println(context.getBean(Shouter.class).shout("xin chào"));
        }
    }
}
