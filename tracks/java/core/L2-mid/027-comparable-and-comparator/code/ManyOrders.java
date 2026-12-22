import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class ManyOrders {
    record Student(String name, int score, String city) {
        @Override
        public String toString() {
            return name + "(" + score + ")";
        }
    }

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>(List.of(
                new Student("Minh", 8, "Huế"),
                new Student("An", 9, null),
                new Student("Lan", 8, "Hà Nội")));

        students.sort(Comparator.comparingInt(Student::score).reversed().thenComparing(Student::name));
        System.out.println("điểm giảm, rồi tên: " + students);

        students.sort(Comparator.comparing(Student::city, Comparator.nullsLast(Comparator.naturalOrder())));
        System.out.println("thành phố, thiếu thì cuối: " + students);
    }
}
