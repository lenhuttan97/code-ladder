public class Main {
    public static void main(String[] args) {
        Notifier email = new EmailNotifier("lan@example.com");
        new OrderService(email).place("sách Java");
        email.sendAll(new String[] {"Đang đóng gói", "Đang giao"});

        RecordingNotifier recorder = new RecordingNotifier();
        new OrderService(recorder).place("bút");
        System.out.println("Ghi lại: " + recorder.getSent());
    }
}
