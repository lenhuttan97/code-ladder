import java.util.ArrayList;
import java.util.List;

public class RecordingPayment implements PaymentMethod {
    private final List<Long> charged = new ArrayList<>();

    @Override
    public void charge(long amount) {
        charged.add(amount);
    }

    @Override
    public String name() {
        return "bản ghi";
    }

    public List<Long> getCharged() {
        return List.copyOf(charged);
    }
}
