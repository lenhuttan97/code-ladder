// Run with: java -Dserver.port=0
package demo;

import org.springframework.boot.SpringApplication;

public class Main {
    public static void main(String[] args) throws Exception {
        try (var context = SpringApplication.run(Application.class, args)) {
            Http.call(context, "GET", "/books");
            Http.call(context, "GET", "/books?author=Code%20Ladder");
            Http.call(context, "GET", "/books/1");
            Http.call(context, "GET", "/books/99");
            Http.call(context, "POST", "/books", "{\"title\":\"Học Git\",\"author\":\"Code Ladder\"}");
            Http.call(context, "POST", "/books", "{\"title\":");
            Http.call(context, "DELETE", "/books/1");
            Http.call(context, "GET", "/books/1");
        }
    }
}
