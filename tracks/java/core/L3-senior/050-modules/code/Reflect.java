import java.lang.reflect.Field;

public class Reflect {
    public static void main(String[] args) throws NoSuchFieldException {
        Field value = String.class.getDeclaredField("value");
        try {
            value.setAccessible(true);
        } catch (RuntimeException error) {
            System.out.println(error.getClass().getSimpleName());
            System.out.println(error.getMessage().replaceAll("@\\w+", ""));
        }
    }
}
