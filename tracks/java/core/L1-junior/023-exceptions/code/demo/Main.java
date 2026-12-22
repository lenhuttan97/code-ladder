public class Main {
    public static void main(String[] args) {
        Account account = new Account(100);
        for (String text : new String[] {"30", "abc", "-5", "500"}) {
            try {
                account.withdraw(Long.parseLong(text));
                System.out.println("Rút " + text + " xong");
            } catch (NumberFormatException e) {
                System.out.println("'" + text + "' không phải số");
            } catch (InsufficientFundsException e) {
                System.out.println("Cần nạp thêm " + e.getMissing());
            } catch (IllegalArgumentException e) {
                System.out.println("Từ chối: " + e.getMessage());
            }
        }
        System.out.println("Số dư: " + account.getBalance());
    }
}
