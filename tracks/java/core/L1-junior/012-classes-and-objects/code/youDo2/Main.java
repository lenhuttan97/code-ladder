public class Main {
    public static void main(String[] args) {
        Counter first = new Counter();
        Counter second = new Counter();
        first.increase();
        first.increase();
        second.increase();
        first.reset();
        System.out.println(first.value);
        System.out.println(second.value);
    }
}
