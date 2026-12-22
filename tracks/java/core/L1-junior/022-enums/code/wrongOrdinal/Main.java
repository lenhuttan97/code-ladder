public class Main {
    public static void main(String[] args) {
        int saved = OldStatus.PAID.ordinal();
        System.out.println(NewStatus.values()[saved]);
    }
}

enum OldStatus {
    NEW, PAID
}

enum NewStatus {
    NEW, WAITING, PAID
}
