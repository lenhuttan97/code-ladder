// Run with: java -Dserver.port=0
package brokenMapping;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
class BookController {
    @GetMapping("/books")
    String all() {
        return "all";
    }

    @GetMapping("/books")
    String newest() {
        return "newest";
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) {
        try (var context = SpringApplication.run(Application.class, args)) {
            System.out.println("không tới được đây");
        } catch (RuntimeException error) {
            Throwable cause = error;
            while (cause.getCause() != null) {
                cause = cause.getCause();
            }
            System.out.println(cause.getClass().getSimpleName() + ": " + cause.getMessage().replace("\n", " "));
            System.exit(1);
        }
    }
}
