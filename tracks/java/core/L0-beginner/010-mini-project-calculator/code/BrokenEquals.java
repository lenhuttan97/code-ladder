import java.util.Scanner;

public class BrokenEquals {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        while (true) {
            String line = sc.nextLine();
            if (line == "q") { // SAI: so sanh tham chieu, khong thoat khi nhap "q"
                break;
            }
        }
    }
}
