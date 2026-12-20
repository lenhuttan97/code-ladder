import java.util.Scanner;

public class BrokenHistory {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double[] history = new double[5];
        int saved = 0;
        while (saved < 7) {
            String line = sc.nextLine();
            if (line.equals("q")) {
                break;
            }
            history[saved] = Double.parseDouble(line); // SAI: khong kiem tra saved < 5
            saved++;
        }
    }
}
