import java.text.Collator;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.PriorityQueue;

public class YouDo {
    record Task(String title, int priority, long createdAt) {}

    static final Comparator<Task> NEXT_TASK =
            Comparator.comparingInt(Task::priority).reversed().thenComparingLong(Task::createdAt);

    static List<String> sortVietnamese(List<String> names) {
        List<String> sorted = new ArrayList<>(names);
        sorted.sort(Collator.getInstance(Locale.of("vi")));
        return sorted;
    }

    public static void main(String[] args) {
        PriorityQueue<Task> queue = new PriorityQueue<>(NEXT_TASK);
        queue.add(new Task("viết tài liệu", 1, 100));
        queue.add(new Task("sửa lỗi thanh toán", 5, 300));
        queue.add(new Task("sửa lỗi đăng nhập", 5, 200));
        while (!queue.isEmpty()) {
            System.out.println(queue.poll().title());
        }

        List<String> names = List.of("Đức", "Ánh", "Bình", "An", "Dung");
        System.out.println("sort mặc định: " + names.stream().sorted().toList());
        System.out.println("tiếng Việt:    " + sortVietnamese(names));

        List<String> sizes = new ArrayList<>(List.of("L", "S", "XL", "M"));
        sizes.sort(Comparator.comparingInt(List.of("S", "M", "L", "XL")::indexOf));
        System.out.println(sizes);
    }
}
