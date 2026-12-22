public class Main {
    public static void main(String[] args) {
        Password password = new Password("mat-khau-mau");
        System.out.println(password.matches("mat-khau-mau"));
        System.out.println(password.matches("sai"));
    }
}
