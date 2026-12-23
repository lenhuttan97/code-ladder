package demo;

import java.util.Optional;
import org.springframework.core.annotation.Order;
import org.springframework.core.env.Environment;
import org.springframework.stereotype.Component;

@Component
@Order(1)
class EnvironmentSource implements ConfigSource {
    private final Environment environment;

    EnvironmentSource(Environment environment) {
        this.environment = environment;
    }

    public Optional<String> get(String key) {
        return Optional.ofNullable(environment.getProperty(key));
    }
}
