public class Main {
    public static void main(String[] args) {
        int total = 0;
        for (String text : new String[] {"100", "2OO", "300"}) {
            try {
                total += Integer.parseInt(text);
            } catch (Exception e) {
            }
        }
        System.out.println("Tổng: " + total);
    }
}
