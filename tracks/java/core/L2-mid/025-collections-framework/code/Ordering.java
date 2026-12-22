import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.TreeMap;
import java.util.TreeSet;

public class Ordering {
    public static void main(String[] args) {
        List<Integer> numbers = List.of(300, 7, 42, 7, 100);
        System.out.println("HashSet có đủ: " + new HashSet<>(numbers).containsAll(numbers));
        System.out.println("LinkedHashSet: " + new LinkedHashSet<>(numbers));
        System.out.println("TreeSet:       " + new TreeSet<>(numbers));

        TreeMap<Integer, String> grades = new TreeMap<>();
        grades.put(0, "Yếu");
        grades.put(5, "Trung bình");
        grades.put(8, "Giỏi");
        System.out.println("7 điểm: " + grades.floorEntry(7).getValue());
    }
}
