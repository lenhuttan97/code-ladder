public class Main {
    public static void main(String[] args) {
        BankAccount[] accounts = {new BankAccount("Lan"), new BankAccount("Minh"), new BankAccount("Hoa")};
        accounts[0].deposit(100);
        accounts[1].deposit(900);
        accounts[2].deposit(400);
        System.out.println(richest(accounts).getOwner());
    }

    static BankAccount richest(BankAccount[] accounts) {
        BankAccount best = accounts[0];
        for (BankAccount account : accounts) {
            if (account.getBalance() > best.getBalance()) {
                best = account;
            }
        }
        return best;
    }
}
