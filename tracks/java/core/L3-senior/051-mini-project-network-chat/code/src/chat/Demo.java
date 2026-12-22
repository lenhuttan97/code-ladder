package chat;

import java.nio.file.Files;
import java.nio.file.Path;

public class Demo {
    public static void main(String[] args) throws Exception {
        Path log = Files.createTempFile("chat", ".log");
        try (ChatServer server = new ChatServer(0, new FileHistory(log));
             TestClient lan = new TestClient(server.port());
             TestClient minh = new TestClient(server.port())) {
            System.out.println("Lan  < " + lan.send("JOIN Lan").read());
            System.out.println("Minh < " + minh.send("JOIN Minh").read());
            System.out.println("Lan  < " + lan.read());
            System.out.println("Minh < " + minh.send("SAY chào cả nhà").read());
            System.out.println("Lan  < " + lan.read());
            minh.send("LEAVE");
            System.out.println("Lan  < " + lan.read());
        }
        try (ChatServer restarted = new ChatServer(0, new FileHistory(log));
             TestClient an = new TestClient(restarted.port())) {
            System.out.println("sau khi khởi động lại, An < " + an.send("JOIN An").read());
        }
        Files.delete(log);
    }
}
