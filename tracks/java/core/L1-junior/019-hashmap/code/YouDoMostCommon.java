import java.util.HashMap;
import java.util.Map;

public class YouDoMostCommon {
    public static void main(String[] args) {
        Map<Character, Integer> counts = new HashMap<>();
        for (char letter : "banana".toCharArray()) {
            counts.merge(letter, 1, Integer::sum);
        }
        Map.Entry<Character, Integer> best = null;
        for (Map.Entry<Character, Integer> entry : counts.entrySet()) {
            if (best == null || entry.getValue() > best.getValue()) {
                best = entry;
            }
        }
        System.out.println(best);
    }
}
