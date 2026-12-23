package misconceptionPrototype;

import jakarta.annotation.PreDestroy;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Scope;

@Scope("prototype")
class Cart {
    @PreDestroy
    void clear() {
        System.out.println("giỏ được dọn");
    }
}

class Checkout {
    private final Cart cart;

    Checkout(Cart cart) {
        this.cart = cart;
    }

    Cart currentCart() {
        return cart;
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Cart.class, Checkout.class)) {
            Checkout checkout = context.getBean(Checkout.class);
            System.out.println("1. hai lần lấy cùng một giỏ: " + (checkout.currentCart() == checkout.currentCart()));
        }
        System.out.println("2. context đã đóng, @PreDestroy của prototype không chạy");
    }
}
