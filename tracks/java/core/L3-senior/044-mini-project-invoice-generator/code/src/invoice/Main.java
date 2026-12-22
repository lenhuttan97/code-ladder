package invoice;

import java.time.Clock;
import java.time.Instant;
import java.time.ZoneId;

public class Main {
    public static void main(String[] args) {
        Clock clock = Clock.fixed(Instant.parse("2026-12-20T03:00:00Z"), ZoneId.of("Asia/Ho_Chi_Minh"));
        InvoiceService service = new InvoiceService(new InMemoryStore(), TaxRule.percent(8), clock);
        String order = """
                2 x Bút bi @ 5.000
                1 x Sách Java @ 185.000
                """;
        System.out.println(new TextInvoice().render(service.create("Trần Lan", order)));
    }
}
