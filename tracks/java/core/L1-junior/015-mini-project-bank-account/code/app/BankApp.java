import java.util.Scanner;

public class BankApp {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.print("Tên bạn: ");
        BankAccount account = new BankAccount(scanner.nextLine());

        while (true) {
            System.out.print("Lệnh (gửi/rút/xem/thoát): ");
            String command = scanner.nextLine();
            if (command.equals("thoát")) {
                System.out.println("Tạm biệt!");
                break;
            }
            switch (command) {
                case "gửi" -> report(account.deposit(readAmount(scanner)));
                case "rút" -> report(account.withdraw(readAmount(scanner)));
                case "xem" -> System.out.println("Số dư: " + account.getBalance());
                default -> System.out.println("Không có lệnh này");
            }
        }
    }

    private static long readAmount(Scanner scanner) {
        System.out.print("Số tiền: ");
        return Long.parseLong(scanner.nextLine());
    }

    private static void report(boolean success) {
        System.out.println(success ? "Xong" : "Không thực hiện được");
    }
}
