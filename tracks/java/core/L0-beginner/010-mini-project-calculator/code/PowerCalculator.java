import java.util.Scanner;

public class PowerCalculator {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        while (true) {
            String line = sc.nextLine();
            if (line.equals("q")) {
                break;
            }
            String[] tokens = line.split(" ");
            if (tokens.length < 3) {
                System.out.println("Lỗi: nhập thiếu hoặc sai định dạng (cần: số số_số_mũ)");
                continue;
            }
            int base = Integer.parseInt(tokens[0]);
            String operator = tokens[1];
            int exp = Integer.parseInt(tokens[2]);
            if (!operator.equals("^")) {
                System.out.println("Lỗi: phép toán không hỗ trợ");
                continue;
            }
            long result = 1;
            for (int i = 0; i < exp; i++) {
                result = result * base;
            }
            System.out.println("Kết quả: " + result);
        }
        sc.close();
    }
}
