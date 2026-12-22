import java.util.List;
import java.util.Map;
import java.util.StringJoiner;

public class YouDo {
    record Sale(String product, int amount) {}

    /** Exercise 1: one way to write a report, open for new formats. */
    interface ReportFormat {
        String write(List<Sale> sales);
    }

    static class CsvFormat implements ReportFormat {
        public String write(List<Sale> sales) {
            StringJoiner lines = new StringJoiner("\n");
            sales.forEach(sale -> lines.add(sale.product() + "," + sale.amount()));
            return lines.toString();
        }
    }

    static class TextFormat implements ReportFormat {
        public String write(List<Sale> sales) {
            int total = sales.stream().mapToInt(Sale::amount).sum();
            return sales.size() + " sales, total " + total;
        }
    }

    /** Exercise 2: the formats come from outside; an unknown name is reported at once. */
    static class ReportService {
        private final Map<String, ReportFormat> formats;

        ReportService(Map<String, ReportFormat> formats) {
            this.formats = Map.copyOf(formats);
        }

        String create(String format, List<Sale> sales) {
            ReportFormat writer = formats.get(format);
            if (writer == null) {
                throw new IllegalArgumentException("unknown format: " + format);
            }
            return writer.write(sales);
        }
    }

    public static void main(String[] args) {
        List<Sale> sales = List.of(new Sale("pen", 5), new Sale("book", 30));
        ReportService service = new ReportService(Map.of("csv", new CsvFormat(), "text", new TextFormat()));
        System.out.println(service.create("csv", sales));
        System.out.println(service.create("text", sales));
        try {
            service.create("pdf", sales);
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
    }
}
