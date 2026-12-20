import java.util.Scanner;

public class BrokenSwitch {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String line = sc.nextLine();
        String[] tokens = line.split(" ");
        double a = Double.parseDouble(tokens[0]);
        double b = Double.parseDouble(tokens[2]);
        String op = tokens[1];
        double result = 0;
        switch (op) {
            case "+": result = a + b; // SAI: thieu break, rot sang nhang "-"
            case "-": result = result - b;
        }
        System.out.println("Kết quả: " + result);
    }
}
