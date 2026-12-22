public class Even {
    public static void main(String[] args) {
        System.out.println(isEven(4));
        System.out.println(isEven(7));
    }

    static boolean isEven(int n) {
        return n % 2 == 0;
    }
}
