package shop.app;

import java.util.ServiceLoader;

import shop.pricing.Discount;

public class Main {
    public static void main(String[] args) {
        for (Discount discount : ServiceLoader.load(Discount.class)) {
            System.out.println(discount.getClass().getSimpleName() + ": " + discount.apply(100));
        }
        System.out.println("module: " + Main.class.getModule().getName());
    }
}
