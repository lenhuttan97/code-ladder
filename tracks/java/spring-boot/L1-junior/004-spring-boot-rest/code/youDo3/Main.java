// Run with: java -Dserver.port=0
package youDo3;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;

@RestController
class JobController {
    @PostMapping("/jobs")
    @ResponseStatus(HttpStatus.ACCEPTED)
    void start() {}
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "POST", "/jobs");
            Http.call(context, "GET", "/jobs");
        }
    }
}
