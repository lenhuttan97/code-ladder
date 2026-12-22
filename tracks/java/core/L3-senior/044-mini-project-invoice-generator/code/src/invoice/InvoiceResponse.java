package invoice;

import java.util.List;

/** What the outside world sees. */
record InvoiceResponse(String number, String issuedOn, String dueOn, String customer,
                       List<Line> lines, long subtotal, long tax, long total) {
    record Line(String product, int quantity, long total) {}
}
