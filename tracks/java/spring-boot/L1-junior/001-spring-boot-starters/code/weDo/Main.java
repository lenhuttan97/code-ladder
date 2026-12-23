package weDo;

import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) {
        var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE);
        try (var context = builder.run(args)) {
            System.out.println("có dispatcherServlet: " + context.containsBean("dispatcherServlet"));
            System.out.println("có jacksonJsonMapper: " + context.containsBean("jacksonJsonMapper"));
        }
    }
}
