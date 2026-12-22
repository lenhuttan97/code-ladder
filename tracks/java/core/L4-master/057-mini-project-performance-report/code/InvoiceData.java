import java.util.ArrayList;
import java.util.List;
import java.util.Random;

final class InvoiceData {
    private InvoiceData() {}

    /** One invoice in twenty is sent twice, like in a real import. */
    static List<Invoice> invoices(int count) {
        Random random = new Random(1);
        List<Invoice> invoices = new ArrayList<>();
        for (int id = 0; id < count; id++) {
            Invoice invoice = new Invoice(id, "customer-" + random.nextInt(500), random.nextInt(1_000_000));
            invoices.add(invoice);
            if (id % 20 == 0) {
                invoices.add(invoice);
            }
        }
        return invoices;
    }
}
