import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;

public class Misconceptions {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("x", ".txt");
        Files.writeString(file, "dữ liệu quý");
        Files.writeString(file, "mới");
        System.out.println("writeString ghi đè: " + Files.readString(file));

        BufferedWriter writer = Files.newBufferedWriter(file);
        writer.write("chưa đóng");
        System.out.println("quên close: " + Files.size(file) + " byte");
        writer.close();
        System.out.println("sau close:  " + Files.size(file) + " byte");
        Files.delete(file);

        try {
            Files.readString(Path.of("khong-co.txt"));
        } catch (NoSuchFileException error) {
            System.out.println("NoSuchFileException: " + error.getMessage());
        }
    }
}
