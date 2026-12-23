package youDo1;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Profile;

@Profile("default")
class FakePayment {}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(FakePayment.class)) {
            System.out.println("không đặt profile, FakePayment có mặt: " + (context.getBeanNamesForType(FakePayment.class).length == 1));
        }
    }
}
