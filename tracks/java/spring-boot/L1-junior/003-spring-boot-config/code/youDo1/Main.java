package youDo1;

import org.springframework.boot.WebApplicationType;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import org.springframework.boot.context.properties.bind.DefaultValue;

@ConfigurationProperties("search")
record SearchProperties(@DefaultValue("10") int limit, @DefaultValue("name") String sortBy) {}

@SpringBootApplication
@EnableConfigurationProperties(SearchProperties.class)
class Application {}

public class Main {
    public static void main(String[] args) {
        var builder = new SpringApplicationBuilder(Application.class).web(WebApplicationType.NONE);
        try (var context = builder.run("--search.limit=25")) {
            System.out.println(context.getBean(SearchProperties.class));
        }
    }
}
