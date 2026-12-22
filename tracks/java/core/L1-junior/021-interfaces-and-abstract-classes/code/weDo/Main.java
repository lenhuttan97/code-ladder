public class Main {
    public static void main(String[] args) {
        Report report = new SalesReport(180_000);
        System.out.println(report.render());
    }
}

abstract class Report {
    private final String title;

    Report(String title) {
        this.title = title;
    }

    abstract String body();

    String render() {
        return "== " + title + " ==\n" + body() + "\n-- Hết --";
    }
}

class SalesReport extends Report {
    private final int total;

    SalesReport(int total) {
        super("Bán hàng");
        this.total = total;
    }

    @Override
    String body() {
        return "Doanh thu: " + total;
    }
}
