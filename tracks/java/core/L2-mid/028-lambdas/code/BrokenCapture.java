import java.util.List;

public class BrokenCapture {
    public static void main(String[] args) {
        int total = 0;
        List.of(1, 2, 3).forEach(n -> total += n);
        System.out.println(total);
    }
}
