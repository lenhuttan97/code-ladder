// Run with: java -Dserver.port=0
package youDo1;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import tools.jackson.databind.json.JsonMapper;

@SpringBootApplication
class Application {
    @Bean
    JsonMapper myMapper() {
        return JsonMapper.builder().build();
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, args)) {
            System.out.println("myMapper: " + context.containsBean("myMapper"));
            System.out.println("jacksonJsonMapper: " + context.containsBean("jacksonJsonMapper"));
        }
    }
}
