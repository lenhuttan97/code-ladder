import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Map<String, String> titles = new HashMap<>();
        titles.put("B1", "Java cơ bản");
        titles.put("B1", "Cuốn khác");
        System.out.println(titles);
    }
}
