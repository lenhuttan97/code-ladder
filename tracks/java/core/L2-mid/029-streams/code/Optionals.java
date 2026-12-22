import java.util.List;
import java.util.Optional;

public class Optionals {
    record User(int id, String name, String email) {}

    static final List<User> USERS = List.of(new User(1, "Lan", "lan@example.com"), new User(2, "Minh", null));

    static Optional<User> findUser(int id) {
        return USERS.stream().filter(user -> user.id() == id).findFirst();
    }

    static String emailDomain(int id) {
        return findUser(id)
                .map(User::email)
                .map(email -> email.substring(email.indexOf('@') + 1))
                .orElse("không có");
    }

    public static void main(String[] args) {
        System.out.println(emailDomain(1) + " | " + emailDomain(2) + " | " + emailDomain(9));
        findUser(1).ifPresent(user -> System.out.println("chào " + user.name()));
        try {
            findUser(9).orElseThrow(() -> new IllegalArgumentException("không có người dùng 9"));
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
    }
}
