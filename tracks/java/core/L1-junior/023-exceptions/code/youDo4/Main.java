import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class Main {
    public static void main(String[] args) {
        try {
            System.out.println(Files.readString(Path.of("khong-co.txt")));
        } catch (IOException e) {
            System.out.println("Không đọc được file");
        }
    }
}
