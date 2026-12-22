import java.util.LinkedHashMap;
import java.util.Map;
import java.util.TreeMap;

public class StockReport {
    public static void main(String[] args) {
        Map<String, Integer> stock = new LinkedHashMap<>();
        stock.put("bút", 10);
        stock.put("vở", 2);
        Map<String, Integer> order = new TreeMap<>(Map.of("bút", 4, "thước", 1, "vở", 5));

        for (Map.Entry<String, Integer> item : order.entrySet()) {
            int available = stock.getOrDefault(item.getKey(), 0);
            if (available < item.getValue()) {
                System.out.println("Thiếu " + item.getKey());
            } else {
                stock.put(item.getKey(), available - item.getValue());
            }
        }
        System.out.println(stock);
    }
}
