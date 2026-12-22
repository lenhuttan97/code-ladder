import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

public class Demo {
    static void serveOne(ServerSocket server) {
        try (Socket client = server.accept();
             BufferedReader in = reader(client);
             PrintWriter out = writer(client)) {
            for (String line = in.readLine(); line != null; line = in.readLine()) {
                out.println("server: " + line.toUpperCase());
            }
        } catch (IOException error) {
            System.out.println("server error: " + error.getMessage());
        }
    }

    static BufferedReader reader(Socket socket) throws IOException {
        return new BufferedReader(new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
    }

    static PrintWriter writer(Socket socket) throws IOException {
        return new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);
    }

    public static void main(String[] args) throws Exception {
        try (ServerSocket server = new ServerSocket(0)) {
            Thread thread = Thread.ofPlatform().start(() -> serveOne(server));
            try (Socket socket = new Socket("localhost", server.getLocalPort());
                 PrintWriter out = writer(socket);
                 BufferedReader in = reader(socket)) {
                out.println("xin chào");
                System.out.println(in.readLine());
                out.println("tạm biệt");
                System.out.println(in.readLine());
            }
            thread.join();
        }
    }
}
