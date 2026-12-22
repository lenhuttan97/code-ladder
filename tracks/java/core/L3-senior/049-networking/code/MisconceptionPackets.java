import java.io.InputStream;
import java.net.ServerSocket;
import java.net.Socket;

public class MisconceptionPackets {
    public static void main(String[] args) throws Exception {
        try (ServerSocket server = new ServerSocket(0);
             Socket sender = new Socket("localhost", server.getLocalPort());
             Socket receiver = server.accept()) {
            sender.setTcpNoDelay(true);
            sender.getOutputStream().write("pen".getBytes());
            sender.getOutputStream().write("book".getBytes());
            Thread.sleep(100);

            InputStream in = receiver.getInputStream();
            byte[] buffer = new byte[100];
            System.out.println("two writes, one read: " + new String(buffer, 0, in.read(buffer)));

            sender.getOutputStream().write("a long message".getBytes());
            Thread.sleep(100);
            byte[] small = new byte[6];
            System.out.println("one write, first read: '" + new String(small, 0, in.read(small)) + "'");
        }
    }
}
