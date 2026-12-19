import java.util.Map;
import java.util.TreeMap;

public class WordCount {
    public static void main(String[] args) {
        String sentence = "the cat and the dog and the bird";
        Map<String, Integer> counts = new TreeMap<>();
        for (String word : sentence.split(" ")) {
            counts.merge(word, 1, Integer::sum);
        }
        for (Map.Entry<String, Integer> e : counts.entrySet()) {
            System.out.println(e.getKey() + "=" + e.getValue());
        }
    }
}
