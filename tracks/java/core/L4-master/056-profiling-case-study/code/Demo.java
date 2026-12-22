import java.util.List;

public class Demo {
    public static void main(String[] args) {
        List<String> lines = List.of("t1 lan /menu 30", "t2 minh /menu 90", "t3 lan /cart 10");
        System.out.println(new SplitSummarizer().summarize(lines));
    }
}
