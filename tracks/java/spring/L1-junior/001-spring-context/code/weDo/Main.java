package weDo;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

class TaxRule {
    long taxOf(long price) {
        return price * 8 / 100;
    }
}

class Checkout {
    private final TaxRule tax;

    Checkout(TaxRule tax) {
        this.tax = tax;
    }

    long total(long price) {
        return price + tax.taxOf(price);
    }
}

public class Main {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext(TaxRule.class, Checkout.class)) {
            System.out.println("tổng: " + context.getBean(Checkout.class).total(100_000));
        }
    }
}
