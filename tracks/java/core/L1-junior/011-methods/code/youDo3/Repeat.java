public class Repeat {
    public static void main(String[] args) {
        System.out.println(line('*', 5));
        System.out.println(line(3));
    }

    static String line(char symbol, int length) {
        String result = "";
        for (int i = 0; i < length; i++) {
            result += symbol;
        }
        return result;
    }

    static String line(int length) {
        return line('-', length);
    }
}
