import java.util.LinkedHashSet;
import java.util.List;

/** One possible solution. Try your own first. */
class FastExporter implements Exporter {
    @Override
    public String export(List<Invoice> invoices) {
        StringBuilder csv = new StringBuilder("id,customer,amount\n");
        long total = 0;
        for (Invoice invoice : new LinkedHashSet<>(invoices)) {
            csv.append(invoice.id()).append(',').append(invoice.customer()).append(',')
                    .append(invoice.amount()).append(System.lineSeparator());
            total += invoice.amount();
        }
        return csv.append("total,,").append(total).append('\n').toString();
    }
}
