import java.util.HashMap;
import java.util.Map;

public class MisconceptionMassAssignment {
    static Map<String, Object> user() {
        return new HashMap<>(Map.of("name", "Lan", "isAdmin", false));
    }

    record UpdateProfile(String name) {}

    public static void main(String[] args) {
        Map<String, Object> request = Map.of("name", "Lan Anh", "isAdmin", true);

        Map<String, Object> copied = user();
        copied.putAll(request);
        System.out.println("copy everything: isAdmin = " + copied.get("isAdmin"));

        Map<String, Object> mapped = user();
        UpdateProfile command = new UpdateProfile((String) request.get("name"));
        mapped.put("name", command.name());
        System.out.println("copy known fields: isAdmin = " + mapped.get("isAdmin") + ", name = " + mapped.get("name"));
    }
}
