public class Initials {
    public static void main(String[] args) {
        String fullName = "Nguyễn Văn An";
        String initials = fullName.substring(0, 1)
                + fullName.substring(7, 8)
                + fullName.substring(11, 12);
        System.out.println(initials);
    }
}
