import java.util.regex.Pattern;

public class Vietnamese {
    public static void main(String[] args) {
        String name = "Trần Thị Đào";
        System.out.println(name.matches("[a-zA-Z ]+") + " " + name.matches("[\\p{L} ]+"));
        System.out.println(Pattern.compile("đào", Pattern.CASE_INSENSITIVE).matcher(name).find());
        System.out.println(Pattern.compile("đào", Pattern.CASE_INSENSITIVE | Pattern.UNICODE_CASE).matcher(name).find());
    }
}
