public class StringEquals {
    public static void main(String[] args) {
        String a = "Xin chào";
        String b = "Xin chào";
        System.out.println(a == b);
        String c = new String("Xin chào");
        System.out.println(a == c);
    }
}
