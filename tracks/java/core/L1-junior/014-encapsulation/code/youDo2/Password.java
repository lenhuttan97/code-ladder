public class Password {
    private final String value;

    public Password(String value) {
        this.value = value;
    }

    public boolean matches(String input) {
        return value.equals(input);
    }
}
