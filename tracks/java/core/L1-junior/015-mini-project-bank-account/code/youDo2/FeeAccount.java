public class FeeAccount {
    private static final long FEE = 1000;
    private long balance;

    public boolean deposit(long amount) {
        if (amount <= 0) {
            return false;
        }
        balance += amount;
        return true;
    }

    public boolean withdraw(long amount) {
        if (amount <= 0 || amount + FEE > balance) {
            return false;
        }
        balance -= amount + FEE;
        return true;
    }

    public long getBalance() {
        return balance;
    }
}
