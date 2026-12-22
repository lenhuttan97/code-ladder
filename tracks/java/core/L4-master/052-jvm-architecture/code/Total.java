public class Total {
    static int total(int price, int count) {
        return price * count + 5;
    }

    public static void main(String[] args) {
        System.out.println(total(10, 3));
    }
}
