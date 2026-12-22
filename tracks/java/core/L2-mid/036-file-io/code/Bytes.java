import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;

public class Bytes {
    static long copy(InputStream input, OutputStream output) throws IOException {
        byte[] buffer = new byte[8192];
        long total = 0;
        int count;
        while ((count = input.read(buffer)) != -1) {
            output.write(buffer, 0, count);
            total += count;
        }
        return total;
    }

    public static void main(String[] args) throws IOException {
        Path source = Files.createTempFile("a", ".bin");
        Path target = Files.createTempFile("b", ".bin");
        Files.write(source, new byte[20_000]);
        try (InputStream input = Files.newInputStream(source); OutputStream output = Files.newOutputStream(target)) {
            System.out.println("đã chép " + copy(input, output) + " byte");
        }
        System.out.println("giống nhau: " + (Files.mismatch(source, target) == -1));

        byte[] text = "trà".getBytes(StandardCharsets.UTF_8);
        System.out.println("3 chữ, " + text.length + " byte; đọc sai bảng mã: " + new String(text, StandardCharsets.ISO_8859_1).length() + " ký tự");
        Files.delete(source);
        Files.delete(target);
    }
}
