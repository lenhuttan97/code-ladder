public class Sign {
    public static void main(String[] args) {
        System.out.println(sign(5));
    }

    static String sign(int n) {
        if (n > 0) {
            return "dương";
        } else if (n < 0) {
            return "âm";
        }
    }
}
