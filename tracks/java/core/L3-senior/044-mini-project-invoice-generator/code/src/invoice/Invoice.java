package invoice;

import java.time.LocalDate;
import java.util.List;

record Invoice(String number, LocalDate issuedOn, LocalDate dueOn, String customer, List<InvoiceLine> lines) {
    Invoice {
        if (lines.isEmpty()) {
            throw new IllegalArgumentException("an invoice needs at least one line");
        }
        lines = List.copyOf(lines);
    }

    long subtotal() {
        return lines.stream().mapToLong(InvoiceLine::total).sum();
    }
}
