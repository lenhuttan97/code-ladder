package youDo1;

import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

public class Main {
    record Book(String title, String borrower) {}

    static Map<String, Long> loansPerBorrower(List<Book> books) {
        return books.stream()
                .filter(b -> b.borrower() != null)
                .collect(Collectors.groupingBy(Book::borrower, java.util.TreeMap::new, Collectors.counting()));
    }

    public static void main(String[] args) {
        var books = List.of(new Book("SQL", "Code Ladder"), new Book("Git", null), new Book("Docker", "Code Ladder"), new Book("Java", "B"));
        System.out.println(loansPerBorrower(books));
    }
}
