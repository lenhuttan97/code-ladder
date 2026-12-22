import java.util.HashMap;
import java.util.Map;

public class LoanDesk {
    private final Map<String, String> borrowerById = new HashMap<>();

    public boolean lend(String id, String person) {
        return borrowerById.putIfAbsent(id, person) == null;
    }

    public void giveBack(String id) {
        borrowerById.remove(id);
    }

    public String borrowerOf(String id) {
        return borrowerById.getOrDefault(id, "chưa ai mượn");
    }
}
