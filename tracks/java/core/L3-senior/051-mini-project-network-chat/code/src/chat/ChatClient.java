package chat;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

/** Usage: ChatClient name. Every typed line is sent, every received line is printed. */
public class ChatClient {
    public static void main(String[] args) throws IOException {
        try (Socket socket = new Socket("localhost", 5000);
             PrintWriter out = new PrintWriter(socket.getOutputStream(), true, StandardCharsets.UTF_8);
             BufferedReader in = new BufferedReader(new InputStreamReader(socket.getInputStream(), StandardCharsets.UTF_8));
             BufferedReader keyboard = new BufferedReader(new InputStreamReader(System.in))) {
            Thread.ofVirtual().start(() -> in.lines().forEach(System.out::println));
            out.println("JOIN " + args[0]);
            for (String line = keyboard.readLine(); line != null; line = keyboard.readLine()) {
                out.println("SAY " + line);
            }
            out.println("LEAVE");
        }
    }
}
