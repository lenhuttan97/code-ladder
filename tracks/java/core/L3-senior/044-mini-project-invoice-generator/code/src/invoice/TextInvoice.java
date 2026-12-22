package invoice;

import java.util.Locale;

/** Turns a response into text. Knows nothing about rules or storage. */
final class TextInvoice {
    private static final Locale VIETNAM = Locale.of("vi", "VN");

    String render(InvoiceResponse invoice) {
        StringBuilder text = new StringBuilder();
        text.append("HÓA ĐƠN ").append(invoice.number()).append('\n');
        text.append(invoice.customer()).append(" | ngày ").append(invoice.issuedOn());
        text.append(" | hạn trả ").append(invoice.dueOn()).append('\n');
        for (InvoiceResponse.Line line : invoice.lines()) {
            text.append("%-12s %3d %12s%n".formatted(line.product(), line.quantity(), money(line.total())));
        }
        text.append("%-16s %12s%n".formatted("Thuế", money(invoice.tax())));
        text.append("%-16s %12s".formatted("Tổng", money(invoice.total())));
        return text.toString();
    }

    private static String money(long amount) {
        return String.format(VIETNAM, "%,d", amount);
    }
}
