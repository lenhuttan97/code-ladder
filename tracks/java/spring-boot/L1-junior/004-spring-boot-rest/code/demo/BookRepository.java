package demo;

import java.time.LocalDate;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.concurrent.ConcurrentSkipListMap;
import java.util.concurrent.atomic.AtomicLong;
import org.springframework.stereotype.Repository;

@Repository
class BookRepository {
    private final Map<Long, Book> books = new ConcurrentSkipListMap<>();
    private final AtomicLong ids = new AtomicLong();

    BookRepository() {
        add("Học SQL", "Khách B");
    }

    Book add(String title, String author) {
        var book = new Book(ids.incrementAndGet(), title, author, LocalDate.of(2026, 1, 1));
        books.put(book.id(), book);
        return book;
    }

    List<Book> all() {
        return List.copyOf(books.values());
    }

    Optional<Book> find(long id) {
        return Optional.ofNullable(books.get(id));
    }

    boolean remove(long id) {
        return books.remove(id) != null;
    }
}
