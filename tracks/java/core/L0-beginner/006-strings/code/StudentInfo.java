public class StudentInfo {
    public static void main(String[] args) {
        String fullName = "Nguyễn Văn An";
        String familyName = fullName.substring(0, 6);
        String givenName = fullName.substring(7);
        int age = 15;
        System.out.println("Họ: " + familyName);
        System.out.println("Tên đệm và tên: " + givenName);
        System.out.printf("Tuổi: %d%n", age);
    }
}
