import java.util.List;

public class Measure {
    static double bestMillis(Exporter exporter, List<Invoice> invoices, int rounds) {
        long best = Long.MAX_VALUE;
        long characters = 0;
        for (int round = 0; round < rounds; round++) {
            long start = System.nanoTime();
            characters += exporter.export(invoices).length();
            best = Math.min(best, System.nanoTime() - start);
        }
        if (characters == 0) {
            throw new AssertionError("nothing was measured");
        }
        return best / 1e6;
    }

    public static void main(String[] args) {
        for (int count : new int[] {2_000, 4_000, 8_000}) {
            List<Invoice> invoices = InvoiceData.invoices(count);
            System.out.printf("%,6d invoices: slow %7.1f ms, fast %5.1f ms%n", count,
                    bestMillis(new SlowExporter(), invoices, 5), bestMillis(new FastExporter(), invoices, 5));
        }
    }
}
