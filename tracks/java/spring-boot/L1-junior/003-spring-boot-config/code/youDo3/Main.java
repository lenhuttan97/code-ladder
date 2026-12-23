package youDo3;

import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;

@SpringBootApplication
class Application {}

public class Main {
    static void show(String... args) {
        var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE);
        try (var context = builder.run(args)) {
            System.out.println(context.getEnvironment().getProperty("greeting"));
        }
    }

    public static void main(String[] args) {
        show();
        show("--customer.name=Code Ladder");
    }
}
