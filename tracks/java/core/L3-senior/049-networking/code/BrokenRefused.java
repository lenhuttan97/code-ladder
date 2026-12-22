import java.net.ServerSocket;
import java.net.Socket;

public class BrokenRefused {
    public static void main(String[] args) throws Exception {
        int freePort;
        try (ServerSocket probe = new ServerSocket(0)) {
            freePort = probe.getLocalPort();
        }
        try {
            new Socket("localhost", freePort).close();
        } catch (java.net.ConnectException error) {
            System.out.println("ConnectException: " + error.getMessage());
            System.exit(1);
        }
    }
}
