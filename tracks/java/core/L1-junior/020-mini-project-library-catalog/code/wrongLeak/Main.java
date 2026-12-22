import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        Shelf shelf = new Shelf();
        shelf.getTitles().clear();
        System.out.println(shelf.getTitles().size());
    }
}

class Shelf {
    private final List<String> titles = new ArrayList<>(List.of("Java", "SQL"));

    List<String> getTitles() {
        return titles;
    }
}
