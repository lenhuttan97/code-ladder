import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Optional;

public class YouDo {
    /** Exercise 1: "not sent" and "sent as empty" are different things in a PATCH request. */
    record Profile(String name, String bio) {
        Profile apply(ProfilePatch patch) {
            return new Profile(patch.name().orElse(name), patch.bio().orElse(bio));
        }
    }

    record ProfilePatch(Optional<String> name, Optional<String> bio) {
        static ProfilePatch from(Map<String, String> body) {
            return new ProfilePatch(Optional.ofNullable(body.get("name")), Optional.ofNullable(body.get("bio")));
        }
    }

    /** Exercise 2: check the shape at the border and report every problem at once. */
    static Map<String, String> validate(Map<String, String> body) {
        Map<String, String> problems = new LinkedHashMap<>();
        if (body.getOrDefault("email", "").isBlank()) {
            problems.put("email", "required");
        }
        String age = body.getOrDefault("age", "");
        if (!age.matches("\\d{1,3}")) {
            problems.put("age", "must be a number");
        }
        return problems;
    }

    public static void main(String[] args) {
        Profile profile = new Profile("Lan", "Thích đọc sách");
        System.out.println(profile.apply(ProfilePatch.from(Map.of("name", "Lan Anh"))));
        System.out.println(profile.apply(ProfilePatch.from(Map.of("bio", ""))));
        System.out.println(validate(Map.of("age", "x")));
        System.out.println(validate(Map.of("email", "a@b.vn", "age", "20")));
    }
}
