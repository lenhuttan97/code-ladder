import java.util.ArrayList;
import java.util.List;

public class Misconceptions {
    record Cart(List<String> items) {}

    record Scores(int[] values) {}

    public static void main(String[] args) {
        List<String> items = new ArrayList<>(List.of("trà"));
        Cart cart = new Cart(items);
        items.add("bánh");
        cart.items().add("sữa");
        System.out.println("bất biến nửa vời: " + cart);

        System.out.println("mảng so theo địa chỉ: " + new Scores(new int[] {1}).equals(new Scores(new int[] {1})));
    }
}
