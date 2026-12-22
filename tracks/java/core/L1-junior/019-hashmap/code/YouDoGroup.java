import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class YouDoGroup {
    public static void main(String[] args) {
        Map<Character, List<String>> groups = new TreeMap<>();
        for (String name : List.of("Lan", "Minh", "Linh")) {
            groups.computeIfAbsent(name.charAt(0), k -> new ArrayList<>()).add(name);
        }
        System.out.println(groups);
    }
}
