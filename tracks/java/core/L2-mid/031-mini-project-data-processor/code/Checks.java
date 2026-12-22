import java.util.List;
import java.util.Map;

/** Exercise solution: small checks without a test library. Run with: java -cp <classes> Checks. */
public class Checks {
    static void check(String name, Object actual, Object expected) {
        if (!actual.equals(expected)) {
            throw new AssertionError(name + ": nhận " + actual + ", cần " + expected);
        }
        System.out.println("ok " + name);
    }

    public static void main(String[] args) {
        var good = SalesReport.parse("2026-01-05, Huế ,trà,2,10\n\n2026-02-01,Huế,trà,1,10", SalesReport::parseSale);
        check("đọc dòng tốt, bỏ dòng trống", good.rows().size(), 2);
        check("cắt khoảng trắng", good.rows().get(0).shop(), "Huế");
        check("tổng theo tháng", SalesReport.totalBy(good.rows(), SalesReport.Sale::month),
                Map.of("2026-01", 20L, "2026-02", 10L));

        var bad = SalesReport.parse("x\n2026-1-1,a,b,1,1\n2026-01-01,a,b,1,\n2026-01-01,a,b,0,5", SalesReport::parseSale);
        check("dòng hỏng được giữ lại", bad.badLines().stream().map(SalesReport.BadLine::number).toList(), List.of(1, 2, 3, 4));

        var large = List.of(new SalesReport.Sale("2026-01-01", "a", "b", 100_000, 100_000));
        check("không tràn số", SalesReport.largest(large).orElseThrow().total(), 10_000_000_000L);
        check("không có đơn nào", SalesReport.largest(List.of()).isEmpty(), true);
        check("bằng nhau thì theo tên", SalesReport.topProducts(List.of(
                new SalesReport.Sale("2026-01-01", "a", "z", 1, 5),
                new SalesReport.Sale("2026-01-01", "a", "b", 1, 5)), sale -> true, 1).get(0).product(), "b");
    }
}
