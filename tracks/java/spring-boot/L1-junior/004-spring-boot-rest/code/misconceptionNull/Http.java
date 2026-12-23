package misconceptionNull;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import org.springframework.context.ApplicationContext;

/** Calls the application that is running in this process and prints what came back. */
final class Http {
    static void call(ApplicationContext context, String method, String path) throws IOException, InterruptedException {
        call(context, method, path, null);
    }

    static void call(ApplicationContext context, String method, String path, String json)
            throws IOException, InterruptedException {
        String port = context.getEnvironment().getProperty("local.server.port");
        var request = HttpRequest.newBuilder(URI.create("http://localhost:" + port + path))
                .method(method, json == null ? HttpRequest.BodyPublishers.noBody() : HttpRequest.BodyPublishers.ofString(json));
        if (json != null) {
            request.header("Content-Type", "application/json");
        }
        try (var client = HttpClient.newHttpClient()) {
            var response = client.send(request.build(), HttpResponse.BodyHandlers.ofString());
            // default error bodies carry a timestamp, which would change on every run
            String body = response.body().contains("\"timestamp\"") ? "" : " " + response.body();
            String location = response.headers().firstValue("location").map(l -> " Location: " + l).orElse("");
            System.out.println(method + " " + path + " -> " + response.statusCode() + location + body);
        }
    }
}
