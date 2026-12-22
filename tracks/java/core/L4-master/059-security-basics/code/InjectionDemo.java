import java.util.List;

public class InjectionDemo {
    public static void main(String[] args) {
        String name = "x' OR '1'='1";
        System.out.println("SELECT * FROM users WHERE name = '" + name + "'");

        String file = "photo.png; rm -rf /";
        System.out.println("sh -c \"convert " + file + "\"");
        System.out.println("arguments: " + new ProcessBuilder(List.of("convert", file)).command());
    }
}
