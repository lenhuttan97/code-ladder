import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.EOFException;
import java.io.IOException;
import java.nio.charset.StandardCharsets;

public class WeDo {
    private static final int MAX_LENGTH = 1024;

    static void writeMessage(DataOutputStream out, String text) throws IOException {
        byte[] body = text.getBytes(StandardCharsets.UTF_8);
        out.writeInt(body.length);
        out.write(body);
    }

    static String readMessage(DataInputStream in) throws IOException {
        int length = in.readInt();
        if (length < 0 || length > MAX_LENGTH) {
            throw new IOException("bad length: " + length);
        }
        return new String(in.readNBytes(length), StandardCharsets.UTF_8);
    }

    public static void main(String[] args) throws IOException {
        ByteArrayOutputStream wire = new ByteArrayOutputStream();
        DataOutputStream out = new DataOutputStream(wire);
        writeMessage(out, "dòng một\ndòng hai");
        writeMessage(out, "phở");

        DataInputStream in = new DataInputStream(new ByteArrayInputStream(wire.toByteArray()));
        System.out.println("[" + readMessage(in) + "]");
        System.out.println("[" + readMessage(in) + "]");
        try {
            readMessage(in);
        } catch (EOFException end) {
            System.out.println("connection closed");
        }
        try {
            readMessage(new DataInputStream(new ByteArrayInputStream("GET / HTTP/1.1".getBytes())));
        } catch (IOException error) {
            System.out.println(error.getMessage());
        }
    }
}
