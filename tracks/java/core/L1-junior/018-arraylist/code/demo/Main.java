import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();
        students.add(new Student("Minh", 7.5));
        students.add(new Student("Lan", 9));
        students.add(new Student("Hoa", 4));
        System.out.println(students);

        students.sort(Comparator.comparing(Student::getScore).reversed());
        System.out.println("Cao nhất: " + students.get(0));

        students.removeIf(student -> student.getScore() < 5);
        double sum = 0;
        for (Student student : students) {
            sum += student.getScore();
        }
        System.out.println(students.size() + " bạn đạt, trung bình " + sum / students.size());
    }
}
