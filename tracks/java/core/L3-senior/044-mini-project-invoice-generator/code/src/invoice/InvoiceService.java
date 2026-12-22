package invoice;

import java.time.Clock;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.List;
import java.util.logging.Logger;

final class InvoiceService {
    private static final Logger log = Logger.getLogger(InvoiceService.class.getName());
    private static final DateTimeFormatter DATE = DateTimeFormatter.ofPattern("dd/MM/uuuu");
    private static final int PAYMENT_DAYS = 14;

    private final OrderParser parser = new OrderParser();
    private final InvoiceStore store;
    private final TaxRule tax;
    private final Clock clock;

    InvoiceService(InvoiceStore store, TaxRule tax, Clock clock) {
        this.store = store;
        this.tax = tax;
        this.clock = clock;
    }

    InvoiceResponse create(String customer, String orderText) {
        List<InvoiceLine> lines = parser.parse(orderText);
        LocalDate today = LocalDate.now(clock);
        String number = "%d-%04d".formatted(today.getYear(), store.nextSequence(today.getYear()));
        Invoice invoice = new Invoice(number, today, today.plusDays(PAYMENT_DAYS), customer, lines);
        store.save(invoice);
        log.info(() -> "invoice " + number + " created, " + lines.size() + " lines");
        return toResponse(invoice);
    }

    private InvoiceResponse toResponse(Invoice invoice) {
        long taxAmount = tax.taxOn(invoice.subtotal());
        List<InvoiceResponse.Line> lines = invoice.lines().stream()
                .map(line -> new InvoiceResponse.Line(line.product(), line.quantity(), line.total()))
                .toList();
        return new InvoiceResponse(invoice.number(), invoice.issuedOn().format(DATE), invoice.dueOn().format(DATE),
                invoice.customer(), lines, invoice.subtotal(), taxAmount, invoice.subtotal() + taxAmount);
    }
}
