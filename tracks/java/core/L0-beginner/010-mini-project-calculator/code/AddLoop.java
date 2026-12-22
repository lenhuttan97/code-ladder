import java.util.Scanner;

public class AddLoop {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double sum = 0;
        while (true) {
            System.out.print("Nhập số hoặc q để thoát: ");
            String line = sc.nextLine();
            if (line.equals("q")) {
                break;
            }
            sum = sum + Double.parseDouble(line);
        }
        System.out.println("Tổng: " + sum);
        sc.close();
    }
}
