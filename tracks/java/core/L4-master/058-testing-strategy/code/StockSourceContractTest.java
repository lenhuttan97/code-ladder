import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.util.Map;

/** Contract level: the same checks for the fake and for the real implementation. */
public class StockSourceContractTest {
    static void check(StockSource source) throws IOException {
        assert source.amount("green tea") == 3 : source;
        assert source.amount("unknown") == 0 : source;
    }

    static HttpServer stockServer() throws IOException {
        HttpServer server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.createContext("/stock", exchange -> {
            String query = exchange.getRequestURI().getQuery();
            byte[] body = "3".getBytes();
            if (query.equals("product=broken")) {
                exchange.sendResponseHeaders(500, -1);
            } else if (query.equals("product=green tea")) {
                exchange.sendResponseHeaders(200, body.length);
                exchange.getResponseBody().write(body);
            } else {
                exchange.sendResponseHeaders(404, -1);
            }
            exchange.close();
        });
        server.start();
        return server;
    }

    public static void main(String[] args) throws IOException {
        check(new FakeStockSource(Map.of("green tea", 3)));

        HttpServer server = stockServer();
        try (HttpClient client = HttpClient.newHttpClient()) {
            URI base = URI.create("http://localhost:" + server.getAddress().getPort());
            HttpStockSource http = new HttpStockSource(client, base);
            check(http);
            assert new Checkout(http).order("broken", 1) == Checkout.Answer.TRY_LATER;
        } finally {
            server.stop(0);
        }
        System.out.println("ok");
    }
}
