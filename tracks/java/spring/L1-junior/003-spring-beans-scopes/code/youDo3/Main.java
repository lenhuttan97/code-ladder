package youDo3;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Lazy;

class Eager {
    Eager() {
        System.out.println("Eager được tạo");
    }
}

@Lazy
class Heavy {
    Heavy() {
        System.out.println("Heavy được tạo");
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Eager.class, Heavy.class)) {
            System.out.println("context đã sẵn sàng");
            context.getBean(Heavy.class);
        }
    }
}
