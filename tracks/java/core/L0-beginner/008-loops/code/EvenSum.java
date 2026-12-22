public class EvenSum {
    public static void main(String[] args) {
        int sum = 0;
        for (int i = 2; i <= 10; i = i + 2) {
            sum = sum + i;
        }
        System.out.println("Tổng số chẵn từ 2 đến 10 là " + sum);
    }
}
