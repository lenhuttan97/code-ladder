import java.util.List;

public class Contract {
    /** Returns the products of a page. */
    static List<String> vague(int page) {
        return List.of();
    }

    /**
     * Returns the products of a page.
     *
     * @param page the page number, starting at 1
     * @return the products, newest first; empty when the page is past the end; never {@code null}
     * @throws IllegalArgumentException if {@code page} is less than 1
     */
    static List<String> precise(int page) {
        if (page < 1) {
            throw new IllegalArgumentException("page starts at 1, got " + page);
        }
        return List.of();
    }

    public static void main(String[] args) {
        System.out.println("vague(0)   -> " + vague(0));
        try {
            precise(0);
        } catch (IllegalArgumentException error) {
            System.out.println("precise(0) -> " + error.getMessage());
        }
    }
}
