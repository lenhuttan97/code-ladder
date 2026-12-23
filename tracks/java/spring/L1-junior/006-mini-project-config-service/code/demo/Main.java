package demo;

import java.util.List;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public class Main {
    public static void main(String[] args) {
        for (String profile : List.of("dev", "prod")) {
            System.out.println("== " + profile);
            var context = new AnnotationConfigApplicationContext();
            context.getEnvironment().setActiveProfiles(profile);
            context.register(AppConfig.class);
            context.refresh();

            ConfigService config = context.getBean(ConfigService.class);
            System.out.println("page-size: " + config.getInt("shop.page-size"));
            System.out.println("mailer: " + config.require("shop.mailer"));
            config.set("shop.page-size", "30");
            config.set("shop.page-size", "30");
            System.out.println("page-size mới: " + config.getInt("shop.page-size"));
            context.close();
        }
    }
}
