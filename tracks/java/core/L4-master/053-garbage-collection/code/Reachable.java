import java.lang.ref.WeakReference;

public class Reachable {
    static class Node {
        Node other;
    }

    static boolean collected(WeakReference<?> reference) throws InterruptedException {
        for (int attempt = 0; attempt < 50 && reference.get() != null; attempt++) {
            System.gc();
            Thread.sleep(10);
        }
        return reference.get() == null;
    }

    public static void main(String[] args) throws InterruptedException {
        Node kept = new Node();
        System.out.println("still used, collected: " + (new WeakReference<>(kept).get() == null));

        Node a = new Node();
        Node b = new Node();
        a.other = b;
        b.other = a;
        WeakReference<Node> watchA = new WeakReference<>(a);
        a = null;
        System.out.println("b still leads to a, collected: " + (b.other == null));
        b = null;
        System.out.println("a cycle nobody reaches, collected: " + collected(watchA));
        System.out.println(kept.other);
    }
}
