public class Main {
    public static void main(String[] args) {
        System.out.println(label(Status.NEW));
    }

    static String label(Status status) {
        return switch (status) {
            case NEW -> "mới";
            case PAID -> "đã trả";
        };
    }
}

enum Status {
    NEW, PAID, CANCELLED
}
