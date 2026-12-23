package youDo3;

import java.util.ArrayList;
import java.util.List;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.event.EventListener;

record UserRegistered(String email) {}

class Signup {
    private final ApplicationEventPublisher events;

    Signup(ApplicationEventPublisher events) {
        this.events = events;
    }

    void register(String email) {
        if (!email.contains("@")) {
            throw new IllegalArgumentException("email sai");
        }
        events.publishEvent(new UserRegistered(email));
    }
}

class Recorder {
    final List<String> seen = new ArrayList<>();

    @EventListener
    void on(UserRegistered event) {
        seen.add(event.email());
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Signup.class, Recorder.class)) {
            Signup signup = context.getBean(Signup.class);
            signup.register("codeladder@example.com");
            try {
                signup.register("sai");
            } catch (IllegalArgumentException error) {
                System.out.println("từ chối: " + error.getMessage());
            }
            System.out.println("sự kiện đã nhận: " + context.getBean(Recorder.class).seen);
        }
    }
}
