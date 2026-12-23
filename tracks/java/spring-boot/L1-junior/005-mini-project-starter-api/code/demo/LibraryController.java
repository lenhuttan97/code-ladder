package demo;

import java.util.List;
import java.util.Map;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
class LibraryController {
    record NewBook(String title) {}

    record Loan(long bookId, String borrower) {}

    private final Library library;

    LibraryController(Library library) {
        this.library = library;
    }

    @GetMapping("/books")
    List<Book> books() {
        return library.all();
    }

    @PostMapping("/books")
    ResponseEntity<Book> add(@RequestBody NewBook request) {
        return ResponseEntity.status(HttpStatus.CREATED).body(library.add(request.title()));
    }

    @PostMapping("/loans")
    ResponseEntity<Map<String, String>> lend(@RequestBody Loan loan) {
        Library.Result result = library.lend(loan.bookId(), loan.borrower());
        HttpStatus status = switch (result) {
            case LENT -> HttpStatus.CREATED;
            case NO_SUCH_BOOK -> HttpStatus.NOT_FOUND;
            case ALREADY_LENT, LIMIT_REACHED -> HttpStatus.CONFLICT;
        };
        return ResponseEntity.status(status).body(Map.of("result", result.name()));
    }

    @DeleteMapping("/loans/{bookId}")
    ResponseEntity<Void> giveBack(@PathVariable long bookId) {
        return library.giveBack(bookId) ? ResponseEntity.noContent().build() : ResponseEntity.notFound().build();
    }
}
