package youDo1;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

class PriceFormatter {
    String format(long price) {
        return price + " đ";
    }
}

class Greeter {
    String greet(String name) {
        return "Chào " + name;
    }
}

class Receipt {
    private final Greeter greeter;
    private final PriceFormatter prices;

    Receipt(Greeter greeter, PriceFormatter prices) {
        this.greeter = greeter;
        this.prices = prices;
    }

    String print(String name, long price) {
        return greeter.greet(name) + ", tổng: " + prices.format(price);
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(Receipt.class, Greeter.class, PriceFormatter.class)) {
            System.out.println(context.getBean(Receipt.class).print("Code Ladder", 90_000));
        }
    }
}
