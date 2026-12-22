public class Main {
    public static void main(String[] args) {
        new SmsNotifier().send("hi");
    }
}

interface Notifier {
    void send(String message);
}

class SmsNotifier implements Notifier {
    @Override
    void send(String message) {
        System.out.println(message);
    }
}
