public class Main {
    public static void main(String[] args) {
        Money money = new Money(50_000);
        System.out.println(money);
        System.out.println("Giá: " + money);
    }
}

class Money {
    private final long amount;

    Money(long amount) {
        this.amount = amount;
    }

    @Override
    public String toString() {
        return amount + " đ";
    }
}
