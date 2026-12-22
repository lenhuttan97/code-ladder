public class Salesperson extends Employee {
    private final long commission;

    public Salesperson(String name, long salary, long commission) {
        super(name, salary);
        this.commission = commission;
    }

    @Override
    public long monthlyPay() {
        return super.monthlyPay() + commission;
    }
}
