public class Main {
    public static void main(String[] args) throws PaymentException {
        RecordingPayment recorder = new RecordingPayment();
        new Order(50_000).pay(recorder);
        System.out.println(recorder.getCharged());
    }
}
