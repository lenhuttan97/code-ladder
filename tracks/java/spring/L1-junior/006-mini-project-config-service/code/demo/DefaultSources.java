package demo;

import java.util.Map;
import java.util.Optional;
import org.springframework.context.annotation.Profile;
import org.springframework.core.annotation.Order;
import org.springframework.stereotype.Component;

@Component
@Profile("dev")
@Order(2)
class DevDefaults implements ConfigSource {
    public Optional<String> get(String key) {
        return Optional.ofNullable(Map.of("shop.page-size", "5", "shop.mailer", "console").get(key));
    }
}

@Component
@Profile("prod")
@Order(2)
class ProdDefaults implements ConfigSource {
    public Optional<String> get(String key) {
        return Optional.ofNullable(Map.of("shop.page-size", "50", "shop.mailer", "smtp").get(key));
    }
}
