public class Main {
    public static void main(String[] args) {
        LimitedAccount lan = new LimitedAccount("Lan", 200);
        lan.deposit(1000);
        System.out.println(lan.withdraw(300));
        System.out.println(lan.withdraw(150));
        System.out.println(lan.describe());
    }
}
