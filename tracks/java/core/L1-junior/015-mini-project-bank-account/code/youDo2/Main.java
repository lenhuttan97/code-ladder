public class Main {
    public static void main(String[] args) {
        FeeAccount account = new FeeAccount();
        account.deposit(50_000);
        System.out.println(account.withdraw(20_000));
        System.out.println(account.withdraw(29_000));
        System.out.println(account.getBalance());
    }
}
