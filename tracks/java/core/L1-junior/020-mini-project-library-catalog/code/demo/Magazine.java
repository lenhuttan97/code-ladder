public class Magazine extends Item {
    public Magazine(String id, String title) {
        super(id, title);
    }

    @Override
    public int loanDays() {
        return 3;
    }

    @Override
    public int lateFeePerDay() {
        return 1_000;
    }
}
