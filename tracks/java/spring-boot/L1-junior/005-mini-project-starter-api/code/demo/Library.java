package demo;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.springframework.stereotype.Service;

@Service
class Library {
    enum Result { LENT, NO_SUCH_BOOK, ALREADY_LENT, LIMIT_REACHED }

    private final Map<Long, Book> books = new LinkedHashMap<>();
    private final LibraryProperties properties;

    Library(LibraryProperties properties) {
        this.properties = properties;
        properties.seed().forEach(this::add);
    }

    synchronized Book add(String title) {
        var book = new Book(books.size() + 1, title, null);
        books.put(book.id(), book);
        return book;
    }

    synchronized List<Book> all() {
        return new ArrayList<>(books.values());
    }

    synchronized Result lend(long bookId, String borrower) {
        Book book = books.get(bookId);
        if (book == null) {
            return Result.NO_SUCH_BOOK;
        }
        if (book.borrower() != null) {
            return Result.ALREADY_LENT;
        }
        long held = books.values().stream().filter(b -> borrower.equals(b.borrower())).count();
        if (held >= properties.loanLimit()) {
            return Result.LIMIT_REACHED;
        }
        books.put(bookId, new Book(bookId, book.title(), borrower));
        return Result.LENT;
    }

    synchronized boolean giveBack(long bookId) {
        Book book = books.get(bookId);
        if (book == null || book.borrower() == null) {
            return false;
        }
        books.put(bookId, new Book(bookId, book.title(), null));
        return true;
    }
}
