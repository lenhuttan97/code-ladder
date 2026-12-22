import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.Comparator;
import java.util.List;
import java.util.stream.Stream;

public class YouDo {
    static List<String> largestFiles(Path folder, int count) throws IOException {
        record Entry(Path path, long size) {}
        try (Stream<Path> paths = Files.walk(folder)) {
            List<Path> files = paths.filter(Files::isRegularFile).toList();
            List<Entry> entries = new java.util.ArrayList<>();
            for (Path file : files) {
                entries.add(new Entry(file, Files.size(file)));
            }
            entries.sort(Comparator.comparingLong(Entry::size).reversed());
            return entries.stream().limit(count).map(entry -> folder.relativize(entry.path()) + " " + entry.size()).toList();
        }
    }

    /** Readers see the old file or the new file, never half of it. */
    static void saveSafely(Path file, String content) throws IOException {
        Path temporary = Files.createTempFile(file.toAbsolutePath().getParent(), "save", ".tmp");
        try {
            Files.writeString(temporary, content);
            Files.move(temporary, file, StandardCopyOption.REPLACE_EXISTING, StandardCopyOption.ATOMIC_MOVE);
        } finally {
            Files.deleteIfExists(temporary);
        }
    }

    static Path resolveInside(Path root, String name) {
        Path base = root.toAbsolutePath().normalize();
        Path target = base.resolve(name).normalize();
        if (!target.startsWith(base)) {
            throw new IllegalArgumentException("ngoài thư mục cho phép: " + name);
        }
        return target;
    }

    public static void main(String[] args) throws IOException {
        Path root = Files.createTempDirectory("root");
        Files.createDirectories(root.resolve("a/b"));
        saveSafely(root.resolve("small.txt"), "x");
        saveSafely(root.resolve("a/b/big.txt"), "x".repeat(50));
        saveSafely(root.resolve("a/b/big.txt"), "y".repeat(40));
        System.out.println(largestFiles(root, 5));
        System.out.println(root.toAbsolutePath().relativize(resolveInside(root, "a/../small.txt")));
        try {
            resolveInside(root, "../../etc/passwd");
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
        try (Stream<Path> paths = Files.walk(root)) {
            for (Path path : paths.sorted(Comparator.reverseOrder()).toList()) {
                Files.delete(path);
            }
        }
    }
}
