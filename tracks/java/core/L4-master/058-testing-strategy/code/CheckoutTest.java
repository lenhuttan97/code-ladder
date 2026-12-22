import java.io.IOException;
import java.util.Map;

/** Unit level: many cases, no network. */
public class CheckoutTest {
    public static void main(String[] args) {
        Checkout checkout = new Checkout(new FakeStockSource(Map.of("tea", 3)));
        assert checkout.order("tea", 3) == Checkout.Answer.ACCEPTED;
        assert checkout.order("tea", 4) == Checkout.Answer.NOT_ENOUGH;
        assert checkout.order("cake", 1) == Checkout.Answer.NOT_ENOUGH;

        Checkout broken = new Checkout(product -> {
            throw new IOException("down");
        });
        assert broken.order("tea", 1) == Checkout.Answer.TRY_LATER;

        try {
            checkout.order("tea", 0);
            throw new AssertionError("0 must be rejected");
        } catch (IllegalArgumentException expected) {
            System.out.println("ok");
        }
    }
}
