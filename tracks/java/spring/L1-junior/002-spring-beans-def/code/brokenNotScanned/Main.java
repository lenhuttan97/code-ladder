package brokenNotScanned;

import org.springframework.beans.BeansException;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;
import org.springframework.stereotype.Service;

class OrderRepository {}

@Service
class ReportService {
    ReportService(OrderRepository orders) {}
}

@Configuration
@ComponentScan
class AppConfig {}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            System.out.println("không tới được đây");
        } catch (BeansException error) {
            System.out.println(error.getClass().getSimpleName());
            System.out.println("nguyên nhân: " + error.getMostSpecificCause().getMessage());
            System.exit(1);
        }
    }
}
