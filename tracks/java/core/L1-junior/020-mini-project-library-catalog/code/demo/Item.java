public class Item {
    private final String id;
    private final String title;
    private boolean borrowed;

    public Item(String id, String title) {
        this.id = id;
        this.title = title;
    }

    public int loanDays() {
        return 14;
    }

    public int lateFeePerDay() {
        return 2_000;
    }

    public int lateFee(int daysKept) {
        int lateDays = Math.max(0, daysKept - loanDays());
        return lateDays * lateFeePerDay();
    }

    public boolean borrow() {
        if (borrowed) {
            return false;
        }
        borrowed = true;
        return true;
    }

    public void giveBack() {
        borrowed = false;
    }

    public String getId() {
        return id;
    }

    public String getTitle() {
        return title;
    }

    @Override
    public String toString() {
        return id + " " + title + (borrowed ? " (đang mượn)" : "");
    }
}
