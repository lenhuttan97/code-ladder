// Run with: java -Dspring.profiles.active=demo-data
package demo;

import org.springframework.boot.SpringApplication;

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/books");
            Http.call(context, "POST", "/loans", "{\"bookId\":1,\"borrower\":\"Code Ladder\"}");
            Http.call(context, "POST", "/loans", "{\"bookId\":1,\"borrower\":\"B\"}");
            Http.call(context, "POST", "/loans", "{\"bookId\":2,\"borrower\":\"Code Ladder\"}");
            Http.call(context, "POST", "/books", "{\"title\":\"Học Docker\"}");
            Http.call(context, "POST", "/loans", "{\"bookId\":3,\"borrower\":\"Code Ladder\"}");
            Http.call(context, "DELETE", "/loans/1");
            Http.call(context, "GET", "/books");
        }
    }
}
