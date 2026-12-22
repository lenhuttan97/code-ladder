package chat;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/** Who is here, and who hears what. Knows nothing about sockets. */
final class Room {
    interface Member {
        void send(Message message);
    }

    private final Map<String, Member> members = new ConcurrentHashMap<>();
    private final History history;

    Room(History history) {
        this.history = history;
    }

    /** Returns false when the name is taken. */
    boolean join(String name, Member member) {
        if (members.putIfAbsent(name, member) != null) {
            return false;
        }
        history.last(5).forEach(line -> member.send(new Message(Message.Type.INFO, line)));
        broadcast(new Message(Message.Type.INFO, name + " đã vào phòng"));
        return true;
    }

    void say(String name, String text) {
        history.add(name + ": " + text);
        broadcast(new Message(Message.Type.SAY, name + ": " + text));
    }

    void leave(String name) {
        if (members.remove(name) != null) {
            broadcast(new Message(Message.Type.INFO, name + " đã rời phòng"));
        }
    }

    int size() {
        return members.size();
    }

    private void broadcast(Message message) {
        members.values().forEach(member -> member.send(message));
    }
}
