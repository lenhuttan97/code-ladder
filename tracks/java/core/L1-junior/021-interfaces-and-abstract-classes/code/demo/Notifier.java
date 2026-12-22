public interface Notifier {
    void send(String message);

    default void sendAll(String[] messages) {
        for (String message : messages) {
            send(message);
        }
    }
}
