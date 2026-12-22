import java.util.HashMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        Map<String, String> titles = new HashMap<>();
        titles.put("B1", "Java cơ bản");
        String title = titles.get("X9");
        System.out.println(title.toUpperCase());
    }
}
