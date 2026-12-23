// Run with: java -Dserver.port=0
package youDo2;

import java.util.concurrent.atomic.AtomicReference;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

record Profile(String name, String email) {}

@RestController
class ProfileController {
    private final AtomicReference<Profile> profile =
            new AtomicReference<>(new Profile("Code Ladder", "codeladder@example.com"));

    @GetMapping("/profile")
    Profile get() {
        return profile.get();
    }

    @PutMapping("/profile")
    Profile replace(@RequestBody Profile next) {
        profile.set(next);
        return next;
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "PUT", "/profile", "{\"name\":\"Code Ladder\"}");
            Http.call(context, "GET", "/profile");
        }
    }
}
