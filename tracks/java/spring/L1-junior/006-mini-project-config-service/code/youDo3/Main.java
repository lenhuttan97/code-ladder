package youDo3;

import java.util.ArrayList;
import java.util.List;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;

record ConfigChanged(String key) {}

class History {
    final List<String> keys = new ArrayList<>();

    @EventListener(condition = "#event.key().startsWith('shop.')")
    void on(ConfigChanged event) {
        keys.add(event.key());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(History.class)) {
            context.publishEvent(new ConfigChanged("shop.page-size"));
            context.publishEvent(new ConfigChanged("log.level"));
            System.out.println("lịch sử: " + context.getBean(History.class).keys);
        }
    }
}
