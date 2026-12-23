package demo;

import java.net.URI;
import java.util.List;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/books")
class BookController {
    private final BookRepository books;

    BookController(BookRepository books) {
        this.books = books;
    }

    @GetMapping
    List<Book> list(@RequestParam(required = false) String author) {
        return books.all().stream().filter(b -> author == null || b.author().equals(author)).toList();
    }

    @GetMapping("/{id}")
    ResponseEntity<Book> get(@PathVariable long id) {
        return ResponseEntity.of(books.find(id));
    }

    @PostMapping
    ResponseEntity<Book> create(@RequestBody NewBook request) {
        Book book = books.add(request.title(), request.author());
        return ResponseEntity.created(URI.create("/books/" + book.id())).body(book);
    }

    @DeleteMapping("/{id}")
    ResponseEntity<Void> delete(@PathVariable long id) {
        return books.remove(id) ? ResponseEntity.noContent().build() : ResponseEntity.notFound().build();
    }
}
