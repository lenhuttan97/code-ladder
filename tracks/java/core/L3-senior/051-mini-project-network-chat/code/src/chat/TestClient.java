package chat;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

/** A client for demos and checks: send one line, read one line, give up after two seconds. */
final class TestClient implements AutoCloseable {
    private final Socket socket;
    private final BufferedReader in;

    TestClient(int port) throws IOException {
        socket = new Socket("localhost", port);
        socket.setSoTimeout(2_000);
        in = new BufferedReader(new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
    }

    TestClient send(String line) throws IOException {
        socket.getOutputStream().write((line + "\n").getBytes(StandardCharsets.UTF_8));
        return this;
    }

    String read() throws IOException {
        return in.readLine();
    }

    @Override public void close() throws IOException {
        socket.close();
    }
}
