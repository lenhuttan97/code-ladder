// Run with: java -Dserver.port=0
package demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
class HelloController {
    @GetMapping("/hello")
    String hello() {
        return "xin chào";
    }
}

@SpringBootApplication
class Application {}

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            for (String bean : new String[] {"dispatcherServlet", "jacksonJsonMapper", "tomcatServletWebServerFactory"}) {
                System.out.println(bean + ": " + context.containsBean(bean));
            }
            Http.call(context, "GET", "/hello");
        }
    }
}
