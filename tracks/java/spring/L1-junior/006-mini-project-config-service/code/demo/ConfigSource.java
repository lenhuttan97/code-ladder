package demo;

import java.util.Optional;

interface ConfigSource {
    Optional<String> get(String key);
}
