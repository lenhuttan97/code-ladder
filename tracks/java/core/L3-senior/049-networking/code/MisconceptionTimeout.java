import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketTimeoutException;

public class MisconceptionTimeout {
    public static void main(String[] args) throws Exception {
        try (ServerSocket silent = new ServerSocket(0);
             Socket socket = new Socket("localhost", silent.getLocalPort())) {
            System.out.println("default read timeout: " + socket.getSoTimeout() + " (0 = wait for ever)");
            socket.setSoTimeout(100);
            try {
                socket.getInputStream().read();
            } catch (SocketTimeoutException error) {
                System.out.println(error.getMessage());
            }
        }
    }
}
