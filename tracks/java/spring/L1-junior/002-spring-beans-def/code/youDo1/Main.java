package youDo1;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;
import org.springframework.stereotype.Component;

@Component("vat")
class TaxRule {}

@Component
class StockKeeper {}

@Configuration
@ComponentScan
class AppConfig {}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            System.out.println("vat: " + context.containsBean("vat"));
            System.out.println("taxRule: " + context.containsBean("taxRule"));
            System.out.println("stockKeeper: " + context.containsBean("stockKeeper"));
        }
    }
}
