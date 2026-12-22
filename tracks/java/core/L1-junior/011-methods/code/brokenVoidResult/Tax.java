public class Tax {
    public static void main(String[] args) {
        int total = addTax(50000) + 1000;
        System.out.println(total);
    }

    static void addTax(int price) {
        System.out.println(price + price / 10);
    }
}
