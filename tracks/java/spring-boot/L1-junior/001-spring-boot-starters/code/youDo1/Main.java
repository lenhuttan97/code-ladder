// Run with: java -Dserver.port=0
package youDo1;

import org.springframework.boot.ApplicationRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

@SpringBootApplication
class Application {
    @Bean
    ApplicationRunner startupMessage() {
        return args -> System.out.println("ứng dụng đã sẵn sàng, đối số: " + args.getOptionValues("shop"));
    }
}

public class Main {
    public static void main(String[] args) {
        SpringApplication.run(Application.class, "--shop=code-ladder").close();
    }
}
