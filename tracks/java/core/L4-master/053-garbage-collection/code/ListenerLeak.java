import java.util.ArrayList;
import java.util.List;

public class ListenerLeak {
    static class PriceFeed {
        private final List<Runnable> listeners = new ArrayList<>();

        AutoCloseable subscribe(Runnable listener) {
            listeners.add(listener);
            return () -> listeners.remove(listener);
        }

        int listenerCount() {
            return listeners.size();
        }
    }

    record Screen(byte[] pixels) {
        void refresh() {
            pixels[0]++;
        }
    }

    @SuppressWarnings("try")
    public static void main(String[] args) throws Exception {
        PriceFeed feed = new PriceFeed();
        for (int visit = 0; visit < 100; visit++) {
            Screen screen = new Screen(new byte[1_000]);
            feed.subscribe(screen::refresh);
        }
        System.out.println("screens kept alive: " + feed.listenerCount());

        PriceFeed fixed = new PriceFeed();
        for (int visit = 0; visit < 100; visit++) {
            Screen screen = new Screen(new byte[1_000]);
            try (AutoCloseable subscription = fixed.subscribe(screen::refresh)) {
                screen.refresh();
            }
        }
        System.out.println("after closing them: " + fixed.listenerCount());
    }
}
