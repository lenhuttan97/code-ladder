import java.util.HashMap;
import java.util.Map;

public class YouDoCapitals {
    public static void main(String[] args) {
        Map<String, String> capitals = new HashMap<>();
        capitals.put("Việt Nam", "Hà Nội");
        capitals.put("Lào", "Viêng Chăn");
        capitals.put("Nhật Bản", "Tokyo");
        System.out.println(capitals.get("Việt Nam"));
        System.out.println(capitals.getOrDefault("Pháp", "không rõ"));
    }
}
