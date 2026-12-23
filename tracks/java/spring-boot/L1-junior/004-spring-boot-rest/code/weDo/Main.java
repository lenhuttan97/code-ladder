// Run with: java -Dserver.port=0
package weDo;

import java.util.Map;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;

@RestController
class StockController {
    private final Map<String, Integer> stock = Map.of("pen", 12);

    @GetMapping("/stock/{item}")
    ResponseEntity<Integer> get(@PathVariable String item) {
        Integer count = stock.get(item);
        return count == null ? ResponseEntity.notFound().build() : ResponseEntity.ok(count);
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/stock/pen");
            Http.call(context, "GET", "/stock/book");
        }
    }
}
