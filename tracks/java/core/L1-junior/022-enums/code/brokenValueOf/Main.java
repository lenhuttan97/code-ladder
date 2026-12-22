public class Main {
    public static void main(String[] args) {
        System.out.println(Status.valueOf("paid"));
    }
}

enum Status {
    NEW, PAID
}
