import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;
import java.util.List;

public class WeDo {
    static List<String> readNotes(Path file) throws IOException {
        try {
            return Files.readAllLines(file);
        } catch (NoSuchFileException error) {
            return List.of();
        }
    }

    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("notes", ".txt");
        Files.writeString(file, "mua trà\nmua bánh\n");
        System.out.println(readNotes(file));
        Files.delete(file);
        System.out.println(readNotes(file));
    }
}
