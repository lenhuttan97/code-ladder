import java.util.Arrays;
import java.util.regex.Pattern;

public class MisconceptionSplit {
    public static void main(String[] args) {
        System.out.println(Arrays.toString("1.5.38".split(".")));
        System.out.println(Arrays.toString("1.5.38".split("\\.")));
        System.out.println(Arrays.toString("a|b".split(Pattern.quote("|"))));
        System.out.println(Arrays.toString("a,b,,".split(",")) + " " + Arrays.toString("a,b,,".split(",", -1)));
    }
}
