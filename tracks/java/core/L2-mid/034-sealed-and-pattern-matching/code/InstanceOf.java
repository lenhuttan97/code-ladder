import java.util.List;

public class InstanceOf {
    static String oldStyle(Object value) {
        if (value instanceof String) {
            String text = (String) value;
            return "chuỗi dài " + text.length();
        }
        return "khác";
    }

    static String newStyle(Object value) {
        if (value instanceof String text && !text.isEmpty()) {
            return "chuỗi dài " + text.length();
        }
        return "khác";
    }

    static String kind(Object value) {
        return switch (value) {
            case null -> "không có gì";
            case Integer n when n < 0 -> "số âm";
            case Integer n -> "số " + n;
            case String text -> "chữ " + text;
            case List<?> list -> "danh sách " + list.size() + " phần tử";
            default -> value.getClass().getSimpleName();
        };
    }

    public static void main(String[] args) {
        System.out.println(oldStyle("abc") + " | " + newStyle("abc") + " | " + newStyle(""));
        System.out.println(kind(-3) + " | " + kind(7) + " | " + kind("trà") + " | " + kind(List.of(1, 2)) + " | " + kind(null) + " | " + kind(1.5));
    }
}
