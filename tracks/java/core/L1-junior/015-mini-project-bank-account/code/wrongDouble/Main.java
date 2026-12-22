public class Main {
    public static void main(String[] args) {
        double balance = 0;
        for (int i = 0; i < 3; i++) {
            balance += 0.1;
        }
        System.out.println(balance);
        System.out.println(balance == 0.3);
    }
}
