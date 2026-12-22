import java.util.Map;

public class StrategyDemo {
    interface ShippingFee {
        int of(int grams);
    }

    static final Map<String, ShippingFee> FEES = Map.of(
            "standard", grams -> 15_000 + grams / 1000 * 2_000,
            "express", grams -> 40_000 + grams / 1000 * 5_000,
            "pickup", grams -> 0);

    static int checkout(int total, int grams, ShippingFee fee) {
        return total + fee.of(grams);
    }

    public static void main(String[] args) {
        for (String name : new String[] {"standard", "express", "pickup"}) {
            System.out.println(name + ": " + checkout(100_000, 2_500, FEES.get(name)));
        }
    }
}
