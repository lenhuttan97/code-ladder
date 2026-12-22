import java.util.ArrayDeque;
import java.util.Deque;

public class YouDo {
    /** Exercise 1: Command. Every change knows how to undo itself. */
    interface Command {
        void run();
        void undo();
    }

    static class Editor {
        private final StringBuilder text = new StringBuilder();
        private final Deque<Command> done = new ArrayDeque<>();

        void append(String addition) {
            execute(new Command() {
                public void run() { text.append(addition); }
                public void undo() { text.setLength(text.length() - addition.length()); }
            });
        }

        void undo() {
            if (!done.isEmpty()) {
                done.pop().undo();
            }
        }

        private void execute(Command command) {
            command.run();
            done.push(command);
        }

        @Override public String toString() { return text.toString(); }
    }

    /** Exercise 2: Decorator. Same interface, extra behaviour around the original. */
    interface Fetcher {
        String fetch(String url);
    }

    record Retrying(Fetcher inner, int attempts) implements Fetcher {
        public String fetch(String url) {
            for (int attempt = 1; ; attempt++) {
                try {
                    return inner.fetch(url);
                } catch (IllegalStateException error) {
                    if (attempt == attempts) {
                        throw error;
                    }
                    System.out.println("attempt " + attempt + " failed");
                }
            }
        }
    }

    public static void main(String[] args) {
        Editor editor = new Editor();
        editor.append("Xin ");
        editor.append("chào");
        editor.undo();
        System.out.println("[" + editor + "]");
        editor.undo();
        editor.undo();
        System.out.println("[" + editor + "]");

        int[] calls = {0};
        Fetcher unstable = url -> {
            if (++calls[0] < 3) {
                throw new IllegalStateException("timeout");
            }
            return "page of " + url;
        };
        System.out.println(new Retrying(unstable, 3).fetch("/home"));
    }
}
