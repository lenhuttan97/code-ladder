package chat;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

/** One connected client: a thread that reads, and a thread that writes from a queue. */
final class ClientSession implements Room.Member, Runnable {
    private static final int MAX_WAITING = 100;
    private static final int IDLE_MILLIS = 300_000;

    private final Socket socket;
    private final Room room;
    private final BlockingQueue<Message> outbox = new ArrayBlockingQueue<>(MAX_WAITING);
    private String name;

    ClientSession(Socket socket, Room room) {
        this.socket = socket;
        this.room = room;
    }

    /** Never blocks the sender: a client that is too slow is disconnected. */
    @Override public void send(Message message) {
        if (!outbox.offer(message)) {
            close();
        }
    }

    @Override public void run() {
        Thread writer = Thread.ofVirtual().start(this::writeLoop);
        try (BufferedReader in = new BufferedReader(new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8))) {
            socket.setSoTimeout(IDLE_MILLIS);
            for (String line = in.readLine(); line != null; line = in.readLine()) {
                if (!handle(line)) {
                    break;
                }
            }
        } catch (IOException disconnected) {
            // The finally block tells the others.
        } finally {
            if (name != null) {
                room.leave(name);
            }
            writer.interrupt();
            close();
        }
    }

    /** Returns false when the client wants to leave. */
    private boolean handle(String line) {
        Message message;
        try {
            message = Message.parse(line);
        } catch (IllegalArgumentException error) {
            send(new Message(Message.Type.ERROR, error.getMessage()));
            return true;
        }
        switch (message.type()) {
            case JOIN -> join(message.text());
            case SAY -> {
                if (name == null) {
                    send(new Message(Message.Type.ERROR, "JOIN first"));
                } else {
                    room.say(name, message.text());
                }
            }
            case LEAVE -> { return false; }
            default -> send(new Message(Message.Type.ERROR, "only the server sends " + message.type()));
        }
        return true;
    }

    private void join(String wanted) {
        if (name != null || !wanted.matches("[\\p{L}\\d_]{1,20}")) {
            send(new Message(Message.Type.ERROR, name != null ? "already joined" : "bad name"));
        } else if (room.join(wanted, this)) {
            name = wanted;
        } else {
            send(new Message(Message.Type.ERROR, "name is taken"));
        }
    }

    private void writeLoop() {
        try (PrintWriter out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8)) {
            while (!out.checkError()) {
                out.println(outbox.take().toLine());
            }
        } catch (IOException | InterruptedException finished) {
            Thread.currentThread().interrupt();
        }
    }

    private void close() {
        try {
            socket.close();
        } catch (IOException ignored) {
            // Nothing left to do with this socket.
        }
    }
}
