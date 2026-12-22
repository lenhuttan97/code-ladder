public class MisconceptionRun {
    public static void main(String[] args) throws InterruptedException {
        Thread worker = new Thread(() -> System.out.println("runs in " + Thread.currentThread().getName()), "worker");
        worker.run();
        worker.start();
        worker.join();
    }
}
