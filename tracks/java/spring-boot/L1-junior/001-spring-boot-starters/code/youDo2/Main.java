// Run with: java -Dserver.port=0
package youDo2;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.jackson.autoconfigure.JacksonAutoConfiguration;

@SpringBootApplication(exclude = JacksonAutoConfiguration.class)
class Application {}

public class Main {
    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, args)) {
            System.out.println("jacksonJsonMapper còn không: " + context.containsBean("jacksonJsonMapper"));
            System.out.println("dispatcherServlet còn không: " + context.containsBean("dispatcherServlet"));
        }
    }
}
