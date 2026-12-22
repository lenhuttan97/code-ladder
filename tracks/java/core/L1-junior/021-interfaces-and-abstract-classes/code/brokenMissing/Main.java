public class Main {
    public static void main(String[] args) {
        new SmsNotifier();
    }
}

interface Notifier {
    void send(String message);
}

class SmsNotifier implements Notifier {
    void send(String phone, String message) {
        System.out.println(phone + message);
    }
}
