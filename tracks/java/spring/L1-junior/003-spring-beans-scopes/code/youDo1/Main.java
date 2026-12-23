package youDo1;

import org.springframework.beans.factory.ObjectProvider;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Scope;

@Scope("prototype")
class Cart {}

class Checkout {
    private final ObjectProvider<Cart> carts;

    Checkout(ObjectProvider<Cart> carts) {
        this.carts = carts;
    }

    Cart newCart() {
        return carts.getObject();
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Cart.class, Checkout.class)) {
            Checkout checkout = context.getBean(Checkout.class);
            System.out.println("mỗi lần một giỏ mới: " + (checkout.newCart() != checkout.newCart()));
        }
    }
}
