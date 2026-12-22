public class Dvd extends Item {
    public Dvd(String id, String title) {
        super(id, title);
    }

    @Override
    public int loanDays() {
        return 7;
    }

    @Override
    public int lateFeePerDay() {
        return 5_000;
    }
}
