package chat;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

public class ChatTest {
    static class MemoryHistory implements History {
        private final List<String> lines = new CopyOnWriteArrayList<>();

        public void add(String line) { lines.add(line); }
        public List<String> last(int count) { return lines.subList(Math.max(0, lines.size() - count), lines.size()); }
    }

    private static void equal(Object expected, Object actual) {
        if (!expected.equals(actual)) {
            throw new AssertionError("expected " + expected + " but got " + actual);
        }
    }

    static void messages() {
        equal(new Message(Message.Type.SAY, "a b"), Message.parse("SAY  a b "));
        equal("SAY one two", new Message(Message.Type.SAY, "one\nLEAVE".replace("LEAVE", "two")).toLine());
        for (String bad : List.of("say hi", "", "SAY " + "x".repeat(600))) {
            try {
                Message.parse(bad);
            } catch (IllegalArgumentException expected) {
                continue;
            }
            throw new AssertionError("accepted: " + bad);
        }
    }

    static void rules(int port) throws Exception {
        try (TestClient lan = new TestClient(port); TestClient other = new TestClient(port)) {
            equal("ERROR JOIN first", lan.send("SAY hi").read());
            equal("ERROR bad name", lan.send("JOIN a b").read());
            equal("INFO Lan đã vào phòng", lan.send("JOIN Lan").read());
            equal("ERROR name is taken", other.send("JOIN Lan").read());
            equal("ERROR already joined", lan.send("JOIN Lan2").read());
            equal("ERROR only the server sends INFO", lan.send("INFO fake").read());
        }
    }

    static void manyClients(ChatServer server, int count) throws Exception {
        List<TestClient> clients = new ArrayList<>();
        for (int i = 0; i < count; i++) {
            TestClient client = new TestClient(server.port()).send("JOIN user" + i);
            while (!client.read().equals("INFO user" + i + " đã vào phòng")) { }
            clients.add(client);
        }
        clients.getFirst().send("SAY to everybody");
        for (TestClient client : clients) {
            String line = client.read();
            while (!line.startsWith("SAY")) {
                line = client.read();
            }
            equal("SAY user0: to everybody", line);
        }
        for (TestClient client : clients) {
            client.close();
        }
        for (int i = 0; i < 100 && server.room().size() > 0; i++) {
            Thread.sleep(10);
        }
        equal(0, server.room().size());
    }

    public static void main(String[] args) throws Exception {
        messages();
        try (ChatServer server = new ChatServer(0, new MemoryHistory())) {
            rules(server.port());
            for (int i = 0; i < 100 && server.room().size() > 0; i++) {
                Thread.sleep(10);
            }
            manyClients(server, 50);
        }
        System.out.println("all checks passed");
    }
}
