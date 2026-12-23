package demo;

import org.springframework.context.event.EventListener;
import org.springframework.stereotype.Component;

@Component
class AuditListener {
    @EventListener
    void on(ConfigChanged event) {
        System.out.println("đổi " + event.key() + ": " + event.before() + " -> " + event.after());
    }
}
