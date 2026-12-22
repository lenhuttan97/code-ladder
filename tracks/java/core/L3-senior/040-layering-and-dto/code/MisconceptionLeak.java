import java.lang.reflect.RecordComponent;

public class MisconceptionLeak {
    record UserEntity(long id, String email, String passwordHash) {}
    record UserResponse(long id, String email) {}

    /** Works like many JSON libraries: it writes every component it finds. */
    static String toJson(Record value) throws ReflectiveOperationException {
        StringBuilder json = new StringBuilder("{");
        for (RecordComponent part : value.getClass().getRecordComponents()) {
            if (json.length() > 1) {
                json.append(", ");
            }
            Object content = part.getAccessor().invoke(value);
            json.append('"').append(part.getName()).append("\": ");
            json.append(content instanceof Number ? content : "\"" + content + "\"");
        }
        return json.append('}').toString();
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        UserEntity entity = new UserEntity(1, "lan@example.com", "$2a$10$abc");
        System.out.println("entity: " + toJson(entity));
        System.out.println("DTO   : " + toJson(new UserResponse(entity.id(), entity.email())));
    }
}
