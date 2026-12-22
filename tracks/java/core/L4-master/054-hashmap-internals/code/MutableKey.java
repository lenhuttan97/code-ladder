import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class MutableKey {
    public static void main(String[] args) {
        List<String> key = new ArrayList<>(List.of("tea"));
        Map<List<String>, Integer> prices = new HashMap<>();
        prices.put(key, 10);

        key.add("milk");
        System.out.println("get:         " + prices.get(key));
        System.out.println("containsKey: " + prices.containsKey(key));
        System.out.println("size:        " + prices.size());
        System.out.println("printed:     " + prices);
    }
}
