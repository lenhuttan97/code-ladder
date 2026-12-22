public class LimitedAccount extends Account {
    private final long limit;

    public LimitedAccount(String owner, long limit) {
        super(owner);
        this.limit = limit;
    }

    @Override
    public boolean withdraw(long amount) {
        if (amount > limit) {
            return false;
        }
        return super.withdraw(amount);
    }
}
