// Run with: java -Dsun.net.httpserver.nodelay=true CallCost
import com.sun.net.httpserver.HttpServer;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.concurrent.Executors;

/** The same question asked inside one process and over HTTP on one machine. */
public class CallCost {
    interface Prices {
        long price(int product) throws Exception;
    }

    static long bestNanosPerCall(Prices prices, int calls) throws Exception {
        long best = Long.MAX_VALUE;
        for (int round = 0; round < 5; round++) {
            long sum = 0;
            long start = System.nanoTime();
            for (int product = 0; product < calls; product++) {
                sum += prices.price(product);
            }
            best = Math.min(best, (System.nanoTime() - start) / calls);
            if (sum == 0) {
                throw new AssertionError();
            }
        }
        return best;
    }

    public static void main(String[] args) throws Exception {
        Prices local = product -> 100L + product % 7;
        HttpServer server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.setExecutor(Executors.newVirtualThreadPerTaskExecutor());
        server.createContext("/price", exchange -> {
            byte[] body = "103".getBytes();
            exchange.sendResponseHeaders(200, body.length);
            exchange.getResponseBody().write(body);
            exchange.close();
        });
        server.start();
        try (HttpClient client = HttpClient.newHttpClient()) {
            URI uri = URI.create("http://localhost:" + server.getAddress().getPort() + "/price");
            HttpRequest request = HttpRequest.newBuilder(uri).build();
            Prices remote = product ->
                    Long.parseLong(client.send(request, HttpResponse.BodyHandlers.ofString()).body());
            long localNanos = Math.max(1, bestNanosPerCall(local, 1_000_000));
            long remoteNanos = bestNanosPerCall(remote, 500);
            if (args.length > 0) {
                System.out.printf("in process: %,d ns, HTTP on one machine: %,d ns%n", localNanos, remoteNanos);
            }
            System.out.println("HTTP is more than 1000 times slower: " + (remoteNanos > 1_000 * localNanos));
        } finally {
            server.stop(0);
        }
    }
}
