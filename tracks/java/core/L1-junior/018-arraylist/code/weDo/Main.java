import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> cart = new ArrayList<>();
        for (String item : new String[] {"sữa", "bánh", "sữa", "trà"}) {
            if (!cart.contains(item)) {
                cart.add(item);
            }
        }
        cart.sort(null);
        System.out.println(cart);
        cart.remove(0);
        System.out.println(cart + " còn " + cart.size());
    }
}
