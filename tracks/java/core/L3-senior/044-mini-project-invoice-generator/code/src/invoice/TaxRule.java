package invoice;

/** Strategy: how much tax an amount carries. */
@FunctionalInterface
interface TaxRule {
    long taxOn(long amount);

    static TaxRule percent(int percent) {
        return amount -> Math.round(amount * percent / 100.0);
    }

    static TaxRule none() {
        return amount -> 0;
    }
}
