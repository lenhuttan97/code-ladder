package chat;

import java.io.IOException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.file.Path;

public final class ChatServer implements AutoCloseable {
    private final ServerSocket server;
    private final Room room;

    ChatServer(int port, History history) throws IOException {
        this.server = new ServerSocket(port, 50, InetAddress.getLoopbackAddress());
        this.room = new Room(history);
        Thread.ofPlatform().name("accept").start(this::acceptLoop);
    }

    int port() {
        return server.getLocalPort();
    }

    Room room() {
        return room;
    }

    private void acceptLoop() {
        while (!server.isClosed()) {
            try {
                Socket socket = server.accept();
                Thread.ofVirtual().start(new ClientSession(socket, room));
            } catch (IOException closed) {
                return;
            }
        }
    }

    @Override public void close() throws IOException {
        server.close();
    }

    public static void main(String[] args) throws IOException {
        ChatServer server = new ChatServer(5000, new FileHistory(Path.of("chat.log")));
        System.out.println("listening on port " + server.port());
    }
}
