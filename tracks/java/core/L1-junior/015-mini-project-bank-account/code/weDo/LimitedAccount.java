public class LimitedAccount {
    private final long limit;
    private long balance;

    public LimitedAccount(long limit) {
        this.limit = limit;
    }

    public LimitedAccount() {
        this(2_000_000);
    }

    public void deposit(long amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public boolean withdraw(long amount) {
        if (amount <= 0 || amount > balance || amount > limit) {
            return false;
        }
        balance -= amount;
        return true;
    }

    public long getBalance() {
        return balance;
    }
}
