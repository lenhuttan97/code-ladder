// Run with: java -Dserver.port=0
package youDo2;

import java.util.List;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
class SearchController {
    private final List<String> titles = List.of("Học SQL", "Học Git", "Đọc sách");

    @GetMapping("/search")
    List<String> search(@RequestParam String q, @RequestParam(defaultValue = "10") int limit) {
        return titles.stream()
                .filter(t -> t.toLowerCase().contains(q.toLowerCase()))
                .limit(Math.min(Math.max(limit, 1), 50))
                .toList();
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/search?q=sql");
            Http.call(context, "GET", "/search?q=h&limit=1");
            Http.call(context, "GET", "/search?q=h&limit=-5");
        }
    }
}
