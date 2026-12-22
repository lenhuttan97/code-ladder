public class PasswordDemo {
    public static void main(String[] args) {
        String lan = Passwords.hash("tea-and-milk".toCharArray());
        String minh = Passwords.hash("tea-and-milk".toCharArray());
        System.out.println("starts with " + lan.substring(0, 7));
        System.out.println("same password, same hash: " + lan.equals(minh));
        System.out.println("right password: " + Passwords.matches("tea-and-milk".toCharArray(), lan));
        System.out.println("wrong password: " + Passwords.matches("tea".toCharArray(), lan));
    }
}
