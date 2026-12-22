package shop.pricing.internal;

import shop.pricing.Discount;

public class Christmas implements Discount {
    @Override public int apply(int price) {
        return price * 75 / 100;
    }
}
