public class WeDo {
    sealed interface Result<T> {}

    record Success<T>(T value) implements Result<T> {}

    record Failure<T>(String reason) implements Result<T> {}

    static Result<Integer> parseAge(String text) {
        if (!text.matches("\\d{1,3}")) {
            return new Failure<>("không phải tuổi: " + text);
        }
        return new Success<>(Integer.parseInt(text));
    }

    static String message(Result<Integer> result) {
        return switch (result) {
            case Success<Integer>(Integer age) when age < 18 -> "chưa đủ tuổi";
            case Success<Integer>(Integer age) -> "chào mừng";
            case Failure<Integer>(String reason) -> "lỗi: " + reason;
        };
    }

    public static void main(String[] args) {
        System.out.println(message(parseAge("20")) + " | " + message(parseAge("15")) + " | " + message(parseAge("abc")));
    }
}
