public class BrokenOrder {
    static String size(Object value) {
        return switch (value) {
            case Integer n -> "số";
            case Integer n when n > 100 -> "số lớn";
            default -> "khác";
        };
    }
}
