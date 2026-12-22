public class Main {
    public static void main(String[] args) {
        LimitedAccount account = new LimitedAccount();
        account.deposit(5_000_000);
        System.out.println(account.withdraw(3_000_000));
        System.out.println(account.withdraw(2_000_000));
        System.out.println(account.getBalance());
    }
}
