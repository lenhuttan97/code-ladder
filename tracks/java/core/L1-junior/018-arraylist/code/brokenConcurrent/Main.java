import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Lan", "Minh", "Hoa"));
        for (String name : names) {
            if (name.equals("Lan")) {
                names.remove(name);
            }
        }
    }
}
