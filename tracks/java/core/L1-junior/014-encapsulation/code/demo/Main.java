public class Main {
    public static void main(String[] args) {
        Course git = new Course("Git", 2);
        for (int i = 1; i <= 3; i++) {
            System.out.println("Người " + i + ": " + (git.enroll() ? "vào lớp" : "hết chỗ"));
        }
        System.out.println(git.getTitle() + " có " + git.getEnrolled() + " người");
    }
}
