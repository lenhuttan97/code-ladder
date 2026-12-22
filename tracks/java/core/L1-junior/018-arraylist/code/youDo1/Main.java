import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> numbers = new ArrayList<>();
        numbers.add(5);
        numbers.add(2);
        numbers.add(9);
        int sum = 0;
        int max = numbers.get(0);
        for (int number : numbers) {
            sum += number;
            if (number > max) {
                max = number;
            }
        }
        System.out.println(sum);
        System.out.println(max);
    }
}
