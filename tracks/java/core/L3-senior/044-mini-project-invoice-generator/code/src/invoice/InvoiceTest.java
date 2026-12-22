package invoice;

import java.time.Clock;
import java.time.Instant;
import java.time.ZoneOffset;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/** Small checks without a test library. The Maven lessons use JUnit. */
public class InvoiceTest {
    private static final Clock NEW_YEARS_EVE = Clock.fixed(Instant.parse("2026-12-31T10:00:00Z"), ZoneOffset.UTC);

    private static void equal(Object expected, Object actual) {
        if (!expected.equals(actual)) {
            throw new AssertionError("expected " + expected + " but got " + actual);
        }
    }

    private static void refused(Runnable action, String message) {
        try {
            action.run();
        } catch (IllegalArgumentException error) {
            equal(message, error.getMessage());
            return;
        }
        throw new AssertionError("nothing was refused");
    }

    public static void main(String[] args) {
        Logger.getLogger(InvoiceService.class.getName()).setLevel(Level.OFF);
        InMemoryStore store = new InMemoryStore();
        InvoiceService service = new InvoiceService(store, TaxRule.percent(10), NEW_YEARS_EVE);

        InvoiceResponse first = service.create("Lan", "3 x Bút @ 1.500");
        equal(List.of("2026-0001", "14/01/2027", 4950L), List.of(first.number(), first.dueOn(), first.total()));
        equal("2026-0002", service.create("Minh", "1 x Vở @ 9.000").number());

        refused(() -> service.create("Lan", "hai cái bút"), "cannot read: 'hai cái bút'");
        refused(() -> service.create("Lan", "0 x Bút @ 5.000"), "invalid line: Bút x0 @5000");
        refused(() -> service.create("Lan", "  \n"), "an invoice needs at least one line");
        equal(2, store.saved.size());

        equal(0L, TaxRule.none().taxOn(1_000));
        equal(1L, TaxRule.percent(8).taxOn(7));
        System.out.println("all checks passed");
    }
}
