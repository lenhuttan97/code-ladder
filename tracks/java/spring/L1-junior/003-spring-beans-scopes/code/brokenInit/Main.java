package brokenInit;

import jakarta.annotation.PostConstruct;
import org.springframework.beans.BeansException;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

class Settings {
    String url;

    @PostConstruct
    void check() {
        if (url == null) {
            throw new IllegalStateException("thiếu url");
        }
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Settings.class)) {
            System.out.println("không tới được đây");
        } catch (BeansException error) {
            System.out.println(error.getClass().getSimpleName());
            System.out.println("nguyên nhân: " + error.getMostSpecificCause().getMessage());
            System.exit(1);
        }
    }
}
