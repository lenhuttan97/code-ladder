import java.util.HashMap;
import java.util.Map;
import java.util.Optional;

public class Demo {
    // ---- domain: the rules, no idea who calls or where it is stored
    static class User {
        private final long id;
        private final String email;
        private final String passwordHash;
        private boolean blocked;

        User(long id, String email, String passwordHash) {
            if (!email.contains("@")) {
                throw new IllegalArgumentException("invalid email");
            }
            this.id = id;
            this.email = email;
            this.passwordHash = passwordHash;
        }

        void block() { blocked = true; }
        long id() { return id; }
        String email() { return email; }
        String passwordHash() { return passwordHash; }
        boolean isBlocked() { return blocked; }
    }

    interface UserRepository {
        User save(User user);
        Optional<User> find(long id);
        long nextId();
    }

    // ---- service: one method per use case
    record RegisterRequest(String email, String password) {}

    record UserResponse(long id, String email, boolean active) {
        static UserResponse from(User user) {
            return new UserResponse(user.id(), user.email(), !user.isBlocked());
        }
    }

    static class UserService {
        private final UserRepository users;

        UserService(UserRepository users) { this.users = users; }

        UserResponse register(RegisterRequest request) {
            User user = new User(users.nextId(), request.email().strip().toLowerCase(), hash(request.password()));
            return UserResponse.from(users.save(user));
        }

        Optional<UserResponse> find(long id) {
            return users.find(id).map(UserResponse::from);
        }

        private String hash(String password) { return "hash-of-" + password.length() + "-chars"; }
    }

    // ---- infrastructure: replaceable
    static class InMemoryUsers implements UserRepository {
        private final Map<Long, User> rows = new HashMap<>();

        public User save(User user) { rows.put(user.id(), user); return user; }
        public Optional<User> find(long id) { return Optional.ofNullable(rows.get(id)); }
        public long nextId() { return rows.size() + 1; }
    }

    public static void main(String[] args) {
        UserService service = new UserService(new InMemoryUsers());
        System.out.println(service.register(new RegisterRequest(" Lan@Example.com ", "s3cret")));
        System.out.println(service.find(1));
        System.out.println(service.find(99));
    }
}
