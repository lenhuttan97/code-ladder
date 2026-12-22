public class Main {
    public static void main(String[] args) {
        BankAccount lan = new BankAccount("Lan");
        BankAccount minh = new BankAccount("Minh");
        lan.withdraw(100_000);
        minh.deposit(100_000);
        System.out.println(lan.getBalance() + " " + minh.getBalance());
    }
}
