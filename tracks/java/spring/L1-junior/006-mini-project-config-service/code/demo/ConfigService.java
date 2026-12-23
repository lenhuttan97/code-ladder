package demo;

import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.concurrent.ConcurrentHashMap;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;

@Service
class ConfigService {
    private final List<ConfigSource> sources;
    private final ApplicationEventPublisher events;
    private final Map<String, String> overrides = new ConcurrentHashMap<>();

    ConfigService(List<ConfigSource> sources, ApplicationEventPublisher events) {
        this.sources = sources;
        this.events = events;
    }

    Optional<String> get(String key) {
        String override = overrides.get(key);
        if (override != null) {
            return Optional.of(override);
        }
        return sources.stream().map(source -> source.get(key)).flatMap(Optional::stream).findFirst();
    }

    String require(String key) {
        return get(key).orElseThrow(() -> new IllegalStateException("thiếu cấu hình " + key));
    }

    int getInt(String key) {
        String value = require(key);
        try {
            return Integer.parseInt(value);
        } catch (NumberFormatException error) {
            throw new IllegalStateException(key + " phải là số, đang là '" + value + "'", error);
        }
    }

    void set(String key, String value) {
        String before = get(key).orElse(null);
        overrides.put(key, value);
        if (!Objects.equals(before, value)) {
            events.publishEvent(new ConfigChanged(key, before, value));
        }
    }
}
