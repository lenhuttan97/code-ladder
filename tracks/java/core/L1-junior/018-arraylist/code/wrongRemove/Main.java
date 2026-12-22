import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> numbers = new ArrayList<>(List.of(5, 1, 7));
        numbers.remove(1);
        System.out.println(numbers);
        numbers.remove(Integer.valueOf(7));
        System.out.println(numbers);
    }
}
