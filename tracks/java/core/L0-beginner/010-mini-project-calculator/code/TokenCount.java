import java.util.Scanner;

public class TokenCount {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int rejected = 0;
        while (true) {
            String line = sc.nextLine();
            if (line.equals("q")) {
                break;
            }
            String[] tokens = line.split(" ");
            if (tokens.length < 3) {
                System.out.println("Lỗi: nhập thiếu hoặc sai định dạng (cần: số phép_tính số)");
                rejected++;
                continue;
            }
            double a = Double.parseDouble(tokens[0]);
            String operator = tokens[1];
            double b = Double.parseDouble(tokens[2]);
            double result = 0;
            boolean ok = true;
            switch (operator) {
                case "+": result = a + b; break;
                case "-": result = a - b; break;
                case "*": result = a * b; break;
                case "/":
                    if (b == 0) {
                        System.out.println("Lỗi: chia cho 0");
                        ok = false;
                    } else {
                        result = a / b;
                    }
                    break;
                case "%":
                    if (b == 0) {
                        System.out.println("Lỗi: chia cho 0");
                        ok = false;
                    } else {
                        result = a % b;
                    }
                    break;
                default:
                    System.out.println("Lỗi: phép toán không hỗ trợ");
                    ok = false;
                    break;
            }
            if (!ok) {
                continue;
            }
            System.out.println("Kết quả: " + result);
        }
        System.out.println("Số dòng bị từ chối: " + rejected);
        sc.close();
    }
}
