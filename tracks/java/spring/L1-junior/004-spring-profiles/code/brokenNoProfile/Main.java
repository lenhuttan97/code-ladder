package brokenNoProfile;

import org.springframework.beans.BeansException;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Profile;

interface Mailer {}

@Profile("dev")
class ConsoleMailer implements Mailer {}

class Signup {
    Signup(Mailer mailer) {}
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(ConsoleMailer.class, Signup.class)) {
            System.out.println("không tới được đây");
        } catch (BeansException error) {
            System.out.println(error.getClass().getSimpleName());
            System.out.println("nguyên nhân: " + error.getMostSpecificCause().getMessage());
            System.exit(1);
        }
    }
}
