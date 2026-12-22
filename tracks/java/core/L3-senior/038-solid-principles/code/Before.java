import java.util.ArrayList;
import java.util.List;

public class Before {
    /** Knows prices, member rules, e-mail and storage. Any of them can force a change here. */
    static class OrderService {
        final List<String> database = new ArrayList<>();

        int place(String product, int price, String memberType) {
            int total = price;
            if (memberType.equals("GOLD")) {
                total = price * 80 / 100;
            } else if (memberType.equals("SILVER")) {
                total = price * 90 / 100;
            }
            database.add(product + ":" + total);
            System.out.println("SMTP connect, send: " + product + " " + total);
            return total;
        }
    }

    public static void main(String[] args) {
        System.out.println(new OrderService().place("book", 100, "GOLD"));
    }
}
