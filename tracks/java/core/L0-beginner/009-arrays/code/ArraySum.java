public class ArraySum {
    public static void main(String[] args) {
        int[] numbers = {5, 10, 15, 20};
        int sum = 0;
        for (int x : numbers) {
            sum = sum + x;
        }
        System.out.println("Tổng: " + sum);
    }
}
