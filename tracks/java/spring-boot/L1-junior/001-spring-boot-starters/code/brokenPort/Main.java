// Run with: java -Dserver.port=tam-muoi
package brokenPort;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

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
            System.out.println(cause.getClass().getSimpleName() + ": " + cause.getMessage());
            System.exit(1);
        }
    }
}
