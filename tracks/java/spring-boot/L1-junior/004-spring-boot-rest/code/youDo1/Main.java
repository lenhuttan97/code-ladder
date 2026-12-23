// Run with: java -Dserver.port=0
package youDo1;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

record Sum(int a, int b, int total) {}

@RestController
class SumController {
    @GetMapping("/sum")
    Sum sum(@RequestParam int a, @RequestParam(defaultValue = "0") int b) {
        return new Sum(a, b, a + b);
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/sum?a=2&b=3");
            Http.call(context, "GET", "/sum?a=2");
            Http.call(context, "GET", "/sum");
            Http.call(context, "GET", "/sum?a=hai");
        }
    }
}
