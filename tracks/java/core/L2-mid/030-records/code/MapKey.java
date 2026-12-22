import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

public class MapKey {
    record Sale(String shop, int month, int total) {}

    public static void main(String[] args) {
        List<Sale> sales = List.of(new Sale("Huế", 1, 100), new Sale("Huế", 1, 50), new Sale("Huế", 2, 70));

        record ShopMonth(String shop, int month) {}
        Map<ShopMonth, Integer> totals = sales.stream().collect(Collectors.groupingBy(
                sale -> new ShopMonth(sale.shop(), sale.month()), Collectors.summingInt(Sale::total)));

        System.out.println(totals.get(new ShopMonth("Huế", 1)) + " " + totals.get(new ShopMonth("Huế", 2)));
    }
}
