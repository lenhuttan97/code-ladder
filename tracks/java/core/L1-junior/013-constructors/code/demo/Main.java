public class Main {
    public static void main(String[] args) {
        Course java = new Course("Java", 12);
        Course git = new Course("Git");
        java.enrolled = 5;
        System.out.println(java.title + ": còn " + java.seatsLeft() + " chỗ");
        System.out.println(git.title + ": còn " + git.seatsLeft() + " chỗ");
    }
}
