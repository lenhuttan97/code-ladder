public class Main {
    public static void main(String[] args) {
        Discount[] discounts = {new PercentDiscount(10), new FixedDiscount(30_000), new NoDiscount()};
        for (Discount discount : discounts) {
            System.out.println(discount.apply(20_000));
        }
    }
}

interface Discount {
    long apply(long price);
}

class PercentDiscount implements Discount {
    private final int percent;

    PercentDiscount(int percent) {
        this.percent = percent;
    }

    @Override
    public long apply(long price) {
        return price - price * percent / 100;
    }
}

class FixedDiscount implements Discount {
    private final long amount;

    FixedDiscount(long amount) {
        this.amount = amount;
    }

    @Override
    public long apply(long price) {
        return Math.max(0, price - amount);
    }
}

class NoDiscount implements Discount {
    @Override
    public long apply(long price) {
        return price;
    }
}
