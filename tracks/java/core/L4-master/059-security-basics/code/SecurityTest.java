import java.nio.file.Path;
import java.util.Map;

public class SecurityTest {
    public static void main(String[] args) {
        String stored = Passwords.hash("secret".toCharArray());
        assert !stored.contains("secret");
        assert Passwords.matches("secret".toCharArray(), stored);
        assert !Passwords.matches("Secret".toCharArray(), stored);

        Orders orders = new Orders(Map.of(1, new Orders.Order(1, "Lan", "Hue")));
        assert orders.find(new Orders.User("Minh", false), 1).isEmpty();
        assert orders.find(new Orders.User("An", true), 1).isPresent();

        Path uploads = Path.of("/srv/uploads");
        assert PathDemo.safe(uploads, "a/../b.png").equals(uploads.resolve("b.png"));
        for (String bad : new String[] {"..", "../uploads-old/x", "/etc/passwd", ""}) {
            try {
                PathDemo.safe(uploads, bad);
                throw new AssertionError(bad);
            } catch (IllegalArgumentException expected) {
                System.out.println("rejected " + bad);
            }
        }
    }
}
