public class Main {
    public static void main(String[] args) {
        System.out.println(sumValid(new String[] {"3", "x", "4"}));
    }

    static int sumValid(String[] texts) {
        int sum = 0;
        for (String text : texts) {
            try {
                sum += Integer.parseInt(text);
            } catch (NumberFormatException e) {
                System.out.println("Bỏ " + text);
            }
        }
        return sum;
    }
}
