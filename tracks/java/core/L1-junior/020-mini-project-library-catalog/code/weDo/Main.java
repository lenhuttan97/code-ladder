import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        List<Book> books = List.of(
            new Book("Java cơ bản", "Lan"),
            new Book("Git cơ bản", "Minh"),
            new Book("Java nâng cao", "Lan"));
        System.out.println(countByAuthor(books));
    }

    static Map<String, Integer> countByAuthor(List<Book> books) {
        Map<String, Integer> counts = new TreeMap<>();
        for (Book book : books) {
            counts.merge(book.author(), 1, Integer::sum);
        }
        return counts;
    }
}

record Book(String title, String author) {
}
