public class Immutable {
    public static void main(String[] args) {
        String name = "lan";
        name.toUpperCase();
        System.out.println(name);
        name = name.toUpperCase();
        System.out.println(name);
    }
}
