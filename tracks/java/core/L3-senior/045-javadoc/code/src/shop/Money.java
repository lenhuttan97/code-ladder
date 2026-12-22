package shop;

import java.util.List;

/**
 * An amount in đồng. Never negative.
 *
 * <p>Example:
 * {@snippet :
 * Money total = new Money(50_000).plus(new Money(20_000)); // @highlight substring="plus"
 * List<Money> parts = total.split(3); // 23334, 23333, 23333
 * }
 *
 * @param amount the number of đồng, zero or more
 */
public record Money(long amount) {
    /**
     * Creates an amount.
     *
     * @throws IllegalArgumentException if {@code amount} is negative
     */
    public Money {
        if (amount < 0) {
            throw new IllegalArgumentException("negative amount: " + amount);
        }
    }

    /**
     * Adds two amounts.
     *
     * @param other the amount to add
     * @return a new amount; this one does not change
     * @throws ArithmeticException if the sum does not fit in a {@code long}
     */
    public Money plus(Money other) {
        return new Money(Math.addExact(amount, other.amount));
    }

    /**
     * Splits the amount into parts that differ by at most one đồng.
     *
     * <p>The parts always add up to this amount. Larger parts come first.
     *
     * @param parts how many parts, at least 1
     * @return an unmodifiable list with exactly {@code parts} elements
     * @throws IllegalArgumentException if {@code parts} is less than 1
     * @see #plus(Money)
     */
    public List<Money> split(int parts) {
        if (parts < 1) {
            throw new IllegalArgumentException("parts must be at least 1");
        }
        long each = amount / parts;
        long extra = amount % parts;
        return java.util.stream.IntStream.range(0, parts)
                .mapToObj(i -> new Money(i < extra ? each + 1 : each))
                .toList();
    }
}
