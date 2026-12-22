public class Main {
    public static void main(String[] args) {
        BankAccount lan = new BankAccount("Lan");
        BankAccount minh = new BankAccount("Minh");

        System.out.println("Gửi: " + lan.deposit(300_000));
        System.out.println("Rút quá: " + lan.withdraw(500_000));
        System.out.println("Gửi số âm: " + lan.deposit(-1));
        System.out.println("Chuyển: " + lan.transferTo(minh, 100_000));
        System.out.println("Chuyển quá: " + minh.transferTo(lan, 900_000));

        System.out.println(lan.getOwner() + ": " + lan.getBalance());
        System.out.println(minh.getOwner() + ": " + minh.getBalance());
    }
}
