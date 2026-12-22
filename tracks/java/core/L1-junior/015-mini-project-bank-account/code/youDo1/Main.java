public class Main {
    public static void main(String[] args) {
        CountedAccount account = new CountedAccount();
        account.deposit(100);
        account.withdraw(500);
        account.withdraw(40);
        System.out.println(account.getTransactionCount());
    }
}
