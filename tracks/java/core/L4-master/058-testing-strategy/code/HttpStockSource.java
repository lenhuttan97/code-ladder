import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;

/** Used in production. */
class HttpStockSource implements StockSource {
    private final HttpClient client;
    private final URI base;

    HttpStockSource(HttpClient client, URI base) {
        this.client = client;
        this.base = base;
    }

    @Override
    public int amount(String product) throws IOException {
        URI uri = base.resolve("/stock?product=" + URLEncoder.encode(product, StandardCharsets.UTF_8).replace("+", "%20"));
        HttpRequest request = HttpRequest.newBuilder(uri).timeout(Duration.ofSeconds(2)).build();
        try {
            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
            return switch (response.statusCode()) {
                case 200 -> Integer.parseInt(response.body().strip());
                case 404 -> 0;
                default -> throw new IOException("stock service answered " + response.statusCode());
            };
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new IOException("interrupted", error);
        }
    }
}
