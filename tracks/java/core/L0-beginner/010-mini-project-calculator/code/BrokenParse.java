import java.util.Scanner;

public class BrokenParse {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String line = sc.nextLine();
        String[] tokens = line.split(" ");
        double a = Double.parseDouble(tokens[0]); // SAI: "abc" khong phai so
        System.out.println(a);
    }
}
