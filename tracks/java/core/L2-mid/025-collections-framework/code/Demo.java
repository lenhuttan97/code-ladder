import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Queue;
import java.util.Set;

public class Demo {
    public static void main(String[] args) {
        List<String> playlist = new ArrayList<>(List.of("Mưa", "Nắng", "Mưa"));
        System.out.println("List  " + playlist + " phần tử 1: " + playlist.get(1));

        Set<String> artists = new HashSet<>(playlist);
        System.out.println("Set   có " + artists.size() + " tên khác nhau, có Mưa: " + artists.contains("Mưa"));

        Queue<String> waiting = new ArrayDeque<>(List.of("Lan", "Minh"));
        waiting.offer("Hoa");
        System.out.println("Queue phục vụ " + waiting.poll() + ", còn " + waiting);

        Map<String, Integer> stock = new HashMap<>(Map.of("trà", 5));
        stock.merge("trà", -1, Integer::sum);
        System.out.println("Map   trà còn " + stock.get("trà") + ", kẹo: " + stock.getOrDefault("kẹo", 0));
    }
}
