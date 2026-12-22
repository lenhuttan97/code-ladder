import java.util.List;

public class WeDo {
    record Student(String name, double score) {}

    public static void main(String[] args) {
        List<Student> students = List.of(new Student("Lan", 9), new Student("Minh", 4.5), new Student("Hoa", 7.5));

        List<String> passed = students.stream()
                .filter(student -> student.score() >= 5)
                .map(Student::name)
                .sorted()
                .toList();
        double average = students.stream().mapToDouble(Student::score).average().orElse(0);

        System.out.println(passed + " " + average);
    }
}
