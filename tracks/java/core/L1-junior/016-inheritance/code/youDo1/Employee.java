public class Employee {
    private final String name;
    private final long salary;

    public Employee(String name, long salary) {
        this.name = name;
        this.salary = salary;
    }

    public long monthlyPay() {
        return salary;
    }

    public String getName() {
        return name;
    }
}
