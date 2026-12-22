import java.nio.file.Path;

public class PathDemo {
    static Path unsafe(Path uploads, String name) {
        return uploads.resolve(name).normalize();
    }

    static Path safe(Path uploads, String name) {
        Path root = uploads.toAbsolutePath().normalize();
        Path file = root.resolve(name).normalize();
        if (!file.startsWith(root) || file.equals(root)) {
            throw new IllegalArgumentException("not inside the upload folder");
        }
        return file;
    }

    public static void main(String[] args) {
        Path uploads = Path.of("/srv/shop/uploads");
        for (String name : new String[] {"logo.png", "../../../etc/passwd", "/etc/passwd"}) {
            String answer;
            try {
                answer = safe(uploads, name).toString();
            } catch (IllegalArgumentException error) {
                answer = "rejected, " + error.getMessage();
            }
            System.out.println(name + "\n  unsafe: " + unsafe(uploads, name) + "\n  safe:   " + answer);
        }
    }
}
