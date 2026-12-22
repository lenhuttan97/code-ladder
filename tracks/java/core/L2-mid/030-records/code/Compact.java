public class Compact {
    record Money(long amount, String currency) {
        Money {
            if (amount < 0) {
                throw new IllegalArgumentException("số tiền âm: " + amount);
            }
            currency = currency.toUpperCase();
        }

        static Money dong(long amount) {
            return new Money(amount, "VND");
        }

        Money plus(Money other) {
            if (!currency.equals(other.currency)) {
                throw new IllegalArgumentException("khác loại tiền: " + currency + " và " + other.currency);
            }
            return new Money(amount + other.amount, currency);
        }

        Money withAmount(long newAmount) {
            return new Money(newAmount, currency);
        }
    }

    public static void main(String[] args) {
        Money price = Money.dong(30_000);
        System.out.println(price.plus(new Money(5_000, "vnd")));
        System.out.println(price.withAmount(1) + " bản gốc " + price);
        for (Runnable action : new Runnable[] {() -> new Money(-1, "VND"), () -> price.plus(new Money(1, "USD"))}) {
            try {
                action.run();
            } catch (IllegalArgumentException error) {
                System.out.println(error.getMessage());
            }
        }
    }
}
