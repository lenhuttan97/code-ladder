public class Main {
    public static void main(String[] args) {
        Door door = new Door();
        door.open();
        try {
            door.open();
        } catch (IllegalStateException e) {
            System.out.println(e.getMessage());
        }
    }
}

class Door {
    private boolean opened;

    void open() {
        if (opened) {
            throw new IllegalStateException("Cửa đang mở");
        }
        opened = true;
    }

    void close() {
        opened = false;
    }
}
