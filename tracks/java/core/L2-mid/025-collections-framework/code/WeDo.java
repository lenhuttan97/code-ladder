import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class WeDo {
    static String firstRepeated(List<String> names) {
        Set<String> seen = new HashSet<>();
        for (String name : names) {
            if (!seen.add(name)) {
                return name;
            }
        }
        return null;
    }

    public static void main(String[] args) {
        System.out.println(firstRepeated(List.of("Lan", "Minh", "Hoa", "Minh", "Lan")));
        System.out.println(firstRepeated(List.of("Lan")));
    }
}
