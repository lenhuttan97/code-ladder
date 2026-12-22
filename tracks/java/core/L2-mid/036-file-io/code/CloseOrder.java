public class CloseOrder {
    record Door(String name) implements AutoCloseable {
        Door {
            System.out.println("mở " + name);
        }

        @Override
        public void close() {
            System.out.println("đóng " + name);
        }
    }

    public static void main(String[] args) {
        try (Door outer = new Door("ngoài"); Door inner = new Door("trong")) {
            System.out.println("đang ở giữa " + outer.name() + " và " + inner.name());
            throw new IllegalStateException("có chuyện");
        } catch (IllegalStateException error) {
            System.out.println("bắt sau khi đóng: " + error.getMessage());
        }
    }
}
