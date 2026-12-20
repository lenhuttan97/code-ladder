import java.util.Scanner;

public class ErrorCount {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int errors = 0;
        while (true) {
            String line = sc.nextLine();
            if (line.equals("q")) {
                break;
            }
            String[] tokens = line.split(" ");
            if (tokens.length < 3) {
                System.out.println("Lỗi: nhập thiếu hoặc sai định dạng (cần: số phép_tính số)");
                errors++;
                continue;
            }
            double a = Double.parseDouble(tokens[0]);
            String operator = tokens[1];
            double b = Double.parseDouble(tokens[2]);
            if (!operator.equals("+") && !operator.equals("-")
                && !operator.equals("*") && !operator.equals("/")
                && !operator.equals("%")) {
                System.out.println("Lỗi: phép toán không hỗ trợ");
                errors++;
                continue;
            }
            if ((operator.equals("/") || operator.equals("%")) && b == 0) {
                System.out.println("Lỗi: chia cho 0");
                errors++;
                continue;
            }
            double result = 0;
            switch (operator) {
                case "+": result = a + b; break;
                case "-": result = a - b; break;
                case "*": result = a * b; break;
                case "/": result = a / b; break;
                case "%": result = a % b; break;
            }
            System.out.println("Kết quả: " + result);
        }
        System.out.println("Số lỗi: " + errors);
        sc.close();
    }
}
