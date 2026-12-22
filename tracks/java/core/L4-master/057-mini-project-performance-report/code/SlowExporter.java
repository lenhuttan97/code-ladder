import java.util.ArrayList;
import java.util.List;

/** The program to improve. The output is right; do not change it. */
class SlowExporter implements Exporter {
    @Override
    public String export(List<Invoice> invoices) {
        List<Invoice> unique = new ArrayList<>();
        for (Invoice invoice : invoices) {
            if (!unique.contains(invoice)) {
                unique.add(invoice);
            }
        }
        String csv = "id,customer,amount\n";
        Long total = 0L;
        for (Invoice invoice : unique) {
            csv += String.format("%d,%s,%d%n", invoice.id(), invoice.customer(), invoice.amount());
            total += invoice.amount();
        }
        return csv + "total,," + total + "\n";
    }
}
