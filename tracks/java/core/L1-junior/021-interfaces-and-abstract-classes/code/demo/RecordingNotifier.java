import java.util.ArrayList;
import java.util.List;

public class RecordingNotifier implements Notifier {
    private final List<String> sent = new ArrayList<>();

    @Override
    public void send(String message) {
        sent.add(message);
    }

    public List<String> getSent() {
        return List.copyOf(sent);
    }
}
