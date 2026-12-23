// Run with: java -Dserver.port=0
package youDo3;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
class BookController {
    record NewBook(String title) {}

    @PostMapping("/books")
    ResponseEntity<String> add(@RequestBody NewBook request) {
        if (request.title() == null || request.title().isBlank()) {
            return ResponseEntity.badRequest().build();
        }
        return ResponseEntity.ok(request.title().strip());
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "POST", "/books", "{\"title\":\"  Git  \"}");
            Http.call(context, "POST", "/books", "{\"title\":\"   \"}");
            Http.call(context, "POST", "/books", "{}");
        }
    }
}
