import java.util.List;

interface Exporter {
    /** Drops repeated invoices, then returns CSV lines and a last line with the total. */
    String export(List<Invoice> invoices);
}
