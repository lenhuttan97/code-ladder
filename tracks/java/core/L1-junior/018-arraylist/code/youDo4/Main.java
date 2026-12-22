import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> fruits = new ArrayList<>(List.of("chuối", "ổi", "cam"));
        fruits.sort(Comparator.comparing(String::length));
        System.out.println(fruits);
    }
}
