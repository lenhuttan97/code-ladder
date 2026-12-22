import java.util.ArrayList;
import java.util.List;
import java.util.function.Predicate;

public class Demo {
    static List<String> filter(List<String> words, Predicate<String> keep) {
        List<String> result = new ArrayList<>();
        for (String word : words) {
            if (keep.test(word)) {
                result.add(word);
            }
        }
        return result;
    }

    public static void main(String[] args) {
        List<String> words = List.of("trà", "bánh mì", "sữa", "cà phê");

        System.out.println(filter(words, new Predicate<String>() {
            @Override
            public boolean test(String word) {
                return word.contains(" ");
            }
        }));
        System.out.println(filter(words, word -> word.contains(" ")));
        System.out.println(filter(words, word -> word.length() == 3));
    }
}
