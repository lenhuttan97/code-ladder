public class Race {
    static int plain = 0;
    static int guarded = 0;
    static final Object LOCK = new Object();

    public static void main(String[] args) throws InterruptedException {
        Runnable work = () -> {
            for (int i = 0; i < 200_000; i++) {
                plain++;
                synchronized (LOCK) {
                    guarded++;
                }
            }
        };
        Thread first = new Thread(work);
        Thread second = new Thread(work);
        first.start();
        second.start();
        first.join();
        second.join();
        System.out.println("plain lost updates: " + (plain < 400_000));
        System.out.println("guarded: " + guarded);
    }
}
