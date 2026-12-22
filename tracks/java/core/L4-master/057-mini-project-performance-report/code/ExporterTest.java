import java.util.List;

public class ExporterTest {
    public static void main(String[] args) {
        for (int count : new int[] {0, 1, 19, 500}) {
            List<Invoice> invoices = InvoiceData.invoices(count);
            assert new FastExporter().export(invoices).equals(new SlowExporter().export(invoices)) : count;
        }
        List<Invoice> many = InvoiceData.invoices(3_000);
        double slow = Measure.bestMillis(new SlowExporter(), many, 5);
        assert slow > 5 * Measure.bestMillis(new FastExporter(), many, 5);
        System.out.println("ok");
    }
}
