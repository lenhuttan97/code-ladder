package misconceptionLate;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Profile;

@Profile("prod")
class AuditLog {}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AuditLog.class)) {
            context.getEnvironment().setActiveProfiles("prod");
            System.out.println("bật profile sau khi context đã chạy, AuditLog: "
                    + context.getBeanNamesForType(AuditLog.class).length);
        }
    }
}
