import java.util.ArrayList;
import java.util.ConcurrentModificationException;
import java.util.List;
import java.util.PriorityQueue;

public class Misconceptions {
    public static void main(String[] args) {
        List<Integer> scores = new ArrayList<>(List.of(4, 9, 3, 8));
        try {
            for (Integer score : scores) {
                if (score < 5) {
                    scores.remove(score);
                }
            }
        } catch (ConcurrentModificationException error) {
            System.out.println("xóa trong for-each: " + error.getClass().getSimpleName());
        }
        List<Integer> passed = new ArrayList<>(List.of(4, 9, 3, 8));
        passed.removeIf(score -> score < 5);
        System.out.println("removeIf: " + passed);

        List<Integer> numbers = new ArrayList<>(List.of(10, 20, 30));
        numbers.remove(1);
        numbers.remove(Integer.valueOf(10));
        System.out.println("remove theo vị trí rồi theo giá trị: " + numbers);

        PriorityQueue<Integer> queue = new PriorityQueue<>(List.of(1, 5, 2, 9, 3));
        System.out.println("in thẳng PriorityQueue: " + queue + ", lấy ra: " + queue.poll() + " " + queue.poll());
    }
}
