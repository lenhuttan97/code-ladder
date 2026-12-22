import java.util.List;

public class Demo {
    sealed interface Payment permits Cash, Card, Transfer {}

    record Cash(long received) implements Payment {}

    record Card(String lastDigits, boolean foreign) implements Payment {}

    record Transfer(String bank) implements Payment {}

    static long fee(Payment payment, long amount) {
        return switch (payment) {
            case Cash cash -> 0;
            case Card card when card.foreign() -> amount * 3 / 100;
            case Card card -> amount / 100;
            case Transfer transfer -> 1_000;
        };
    }

    static String describe(Payment payment) {
        return switch (payment) {
            case Cash(long received) -> "tiền mặt, đưa " + received;
            case Card(String digits, boolean foreign) -> "thẻ *" + digits;
            case Transfer(String bank) -> "chuyển khoản " + bank;
        };
    }

    public static void main(String[] args) {
        for (Payment payment : List.of(new Cash(200_000), new Card("4242", true), new Card("1111", false), new Transfer("VCB"))) {
            System.out.println(describe(payment) + ": phí " + fee(payment, 100_000));
        }
    }
}
