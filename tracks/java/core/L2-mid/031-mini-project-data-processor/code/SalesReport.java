import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.TreeMap;
import java.util.function.Function;
import java.util.function.Predicate;
import java.util.stream.Collectors;

public class SalesReport {
    record Sale(String date, String shop, String product, int quantity, int unitPrice) {
        Sale {
            if (quantity <= 0 || unitPrice <= 0) {
                throw new IllegalArgumentException("số lượng và giá phải dương");
            }
        }

        long total() {
            return (long) quantity * unitPrice;
        }

        String month() {
            return date.substring(0, 7);
        }
    }

    record BadLine(int number, String text, String reason) {}

    /** Parsed rows, plus every line that could not be read. */
    record ParseResult<T>(List<T> rows, List<BadLine> badLines) {}

    record ProductTotal(String product, long total) {}

    static <T> ParseResult<T> parse(String text, Function<String, T> parseLine) {
        List<T> rows = new ArrayList<>();
        List<BadLine> badLines = new ArrayList<>();
        int number = 0;
        for (String line : text.lines().toList()) {
            number++;
            if (line.isBlank()) {
                continue;
            }
            try {
                rows.add(parseLine.apply(line));
            } catch (IllegalArgumentException error) {
                badLines.add(new BadLine(number, line, error.getMessage()));
            }
        }
        return new ParseResult<>(List.copyOf(rows), List.copyOf(badLines));
    }

    static Sale parseSale(String line) {
        String[] parts = line.split(",", -1);
        if (parts.length != 5) {
            throw new IllegalArgumentException("cần 5 cột, có " + parts.length);
        }
        if (!parts[0].matches("\\d{4}-\\d{2}-\\d{2}")) {
            throw new IllegalArgumentException("ngày sai: " + parts[0]);
        }
        return new Sale(parts[0], parts[1].strip(), parts[2].strip(),
                Integer.parseInt(parts[3].strip()), Integer.parseInt(parts[4].strip()));
    }

    static <K extends Comparable<K>> Map<K, Long> totalBy(List<Sale> sales, Function<Sale, K> key) {
        return sales.stream().collect(Collectors.groupingBy(key, TreeMap::new, Collectors.summingLong(Sale::total)));
    }

    static List<ProductTotal> topProducts(List<Sale> sales, Predicate<Sale> filter, int count) {
        return totalBy(sales.stream().filter(filter).toList(), Sale::product).entrySet().stream()
                .map(entry -> new ProductTotal(entry.getKey(), entry.getValue()))
                .sorted(Comparator.comparingLong(ProductTotal::total).reversed().thenComparing(ProductTotal::product))
                .limit(count)
                .toList();
    }

    static Optional<Sale> largest(List<Sale> sales) {
        return sales.stream().max(Comparator.comparingLong(Sale::total));
    }

    static final String SAMPLE = """
            2026-01-05,Huế,trà,10,30000
            2026-01-09,Huế,bánh,4,45000
            2026-01-20,Đà Lạt,trà,3,30000
            hỏng rồi
            2026-02-02,Huế,trà,-1,30000

            2026-02-11,Đà Lạt,sữa,12,25000
            2026-02-12,Đà Lạt,bánh,hai,45000
            """;

    public static void main(String[] args) {
        ParseResult<Sale> result = parse(SAMPLE, SalesReport::parseSale);
        List<Sale> sales = result.rows();

        System.out.println("Đọc được " + sales.size() + " dòng");
        result.badLines().forEach(bad -> System.out.println("  bỏ dòng " + bad.number() + ": " + bad.reason()));
        System.out.println("Theo tháng:    " + totalBy(sales, Sale::month));
        System.out.println("Theo cửa hàng: " + totalBy(sales, Sale::shop));
        topProducts(sales, sale -> sale.shop().equals("Huế"), 2)
                .forEach(top -> System.out.println("  Huế bán " + top.product() + ": " + top.total()));
        System.out.println("Đơn lớn nhất: " + largest(sales).map(Sale::product).orElse("không có"));
    }
}
