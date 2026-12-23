package misconceptionNoSource;

import java.util.List;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

interface Source {}

class ConfigService {
    ConfigService(List<Source> sources) {
        System.out.println("số nguồn: " + sources.size());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(ConfigService.class)) {
            System.out.println("context vẫn khởi động");
        }
    }
}
