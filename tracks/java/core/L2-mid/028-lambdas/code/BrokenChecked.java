import java.nio.file.Files;
import java.nio.file.Path;
import java.util.function.Function;

public class BrokenChecked {
    public static void main(String[] args) {
        Function<Path, String> read = path -> Files.readString(path);
    }
}
