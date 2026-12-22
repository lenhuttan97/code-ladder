import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.InetSocketAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.TreeMap;

public class YouDo {
    /** Exercise 1: a tiny protocol: SET key value, GET key. */
    static class Store {
        private final Map<String, String> values = new TreeMap<>();

        synchronized String answer(String request) {
            String[] parts = request.split(" ", 3);
            return switch (parts[0]) {
                case "SET" -> {
                    if (parts.length < 3) {
                        yield "ERROR usage: SET key value";
                    }
                    values.put(parts[1], parts[2]);
                    yield "OK";
                }
                case "GET" -> parts.length == 2 && values.containsKey(parts[1]) ? "VALUE " + values.get(parts[1]) : "NONE";
                default -> "ERROR unknown command";
            };
        }
    }

    static void serve(ServerSocket server, Store store) {
        while (true) {
            Socket client;
            try {
                client = server.accept();
            } catch (IOException closed) {
                return;
            }
            Thread.ofVirtual().start(() -> talk(client, store));
        }
    }

    static void talk(Socket client, Store store) {
        try (client;
             BufferedReader in = new BufferedReader(new InputStreamReader(client.getInputStream(), StandardCharsets.UTF_8));
             PrintWriter out = new PrintWriter(client.getOutputStream(), true, StandardCharsets.UTF_8)) {
            client.setSoTimeout(5_000);
            in.lines().map(store::answer).forEach(out::println);
        } catch (IOException | java.io.UncheckedIOException lost) {
            System.out.println("client left: " + lost.getMessage());
        }
    }

    /** Exercise 2: is somebody listening there? */
    static boolean isOpen(int port) {
        try (Socket socket = new Socket()) {
            socket.connect(new InetSocketAddress("localhost", port), 200);
            return true;
        } catch (IOException refused) {
            return false;
        }
    }

    public static void main(String[] args) throws Exception {
        ServerSocket server = new ServerSocket(0);
        Store store = new Store();
        Thread.ofPlatform().daemon().start(() -> serve(server, store));

        try (Socket first = new Socket("localhost", server.getLocalPort());
             Socket second = new Socket("localhost", server.getLocalPort())) {
            for (String request : new String[] {"SET city Hà Nội", "GET city", "GET x", "SET a", "HELLO"}) {
                System.out.println(request + " -> " + ask(first, request));
            }
            System.out.println("other client: " + ask(second, "GET city"));
        }
        System.out.println("open: " + isOpen(server.getLocalPort()));
        server.close();
        System.out.println("open: " + isOpen(server.getLocalPort()));
    }

    static String ask(Socket socket, String request) throws IOException {
        socket.getOutputStream().write((request + "\n").getBytes(StandardCharsets.UTF_8));
        java.io.ByteArrayOutputStream bytes = new java.io.ByteArrayOutputStream();
        for (int b = socket.getInputStream().read(); b != '\n' && b >= 0; b = socket.getInputStream().read()) {
            bytes.write(b);
        }
        return bytes.toString(StandardCharsets.UTF_8).strip();
    }
}
