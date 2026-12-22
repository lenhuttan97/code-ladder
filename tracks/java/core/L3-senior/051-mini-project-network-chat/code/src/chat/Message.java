package chat;

/** One line on the wire: "TYPE text". Pure text handling, no sockets. */
record Message(Type type, String text) {
    enum Type { JOIN, SAY, LEAVE, INFO, ERROR }

    static final int MAX_LENGTH = 500;

    static Message parse(String line) {
        if (line.length() > MAX_LENGTH) {
            throw new IllegalArgumentException("message is too long");
        }
        int space = line.indexOf(' ');
        String name = space < 0 ? line : line.substring(0, space);
        String text = space < 0 ? "" : line.substring(space + 1).strip();
        for (Type type : Type.values()) {
            if (type.name().equals(name)) {
                return new Message(type, text);
            }
        }
        throw new IllegalArgumentException("unknown command: " + name);
    }

    String toLine() {
        return type + " " + text.replaceAll("[\\r\\n]+", " ");
    }
}
