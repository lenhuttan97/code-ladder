import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.stream.Stream;

public class LargeFile {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("log", ".txt");
        try {
            try (BufferedWriter writer = Files.newBufferedWriter(file)) {
                for (int i = 1; i <= 100_000; i++) {
                    writer.write((i % 1000 == 0 ? "ERROR " : "INFO ") + i);
                    writer.newLine();
                }
            }

            int errors = 0;
            try (BufferedReader reader = Files.newBufferedReader(file)) {
                String line;
                while ((line = reader.readLine()) != null) {
                    if (line.startsWith("ERROR")) {
                        errors++;
                    }
                }
            }
            System.out.println("đọc từng dòng: " + errors);

            try (Stream<String> lines = Files.lines(file)) {
                System.out.println("dùng stream:   " + lines.filter(line -> line.startsWith("ERROR")).count());
            }
        } finally {
            Files.delete(file);
        }
    }
}
