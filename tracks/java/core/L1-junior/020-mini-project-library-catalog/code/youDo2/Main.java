import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Item> items = List.of(new Item("B2", "SQL"), new Item("B1", "Java"));
        System.out.println(sortedByTitle(items));
        System.out.println(items);
    }

    static List<Item> sortedByTitle(List<Item> items) {
        List<Item> sorted = new ArrayList<>(items);
        sorted.sort(Comparator.comparing(Item::getTitle));
        return sorted;
    }
}
