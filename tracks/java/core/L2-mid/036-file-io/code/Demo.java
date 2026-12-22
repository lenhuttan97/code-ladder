import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.List;

public class Demo {
    public static void main(String[] args) throws IOException {
        Path folder = Files.createTempDirectory("demo");
        Path file = folder.resolve("menu.txt");

        Files.writeString(file, "trà 30000\n");
        Files.write(file, List.of("bánh 45000", "sữa 25000"), StandardOpenOption.APPEND);

        System.out.println(Files.readAllLines(file));
        System.out.println(file.getFileName() + ", " + Files.size(file) + " byte, tồn tại: " + Files.exists(file));

        Files.delete(file);
        Files.delete(folder);
        System.out.println("tồn tại: " + Files.exists(file));
    }
}
