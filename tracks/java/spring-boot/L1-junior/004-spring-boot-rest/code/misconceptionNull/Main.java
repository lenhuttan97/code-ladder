// Run with: java -Dserver.port=0
package misconceptionNull;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;

record Book(long id) {}

@RestController
class BookController {
    @GetMapping("/books/{id}")
    Book get(@PathVariable long id) {
        return null; // not found, or so the author thinks
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/books/99");
        }
    }
}
