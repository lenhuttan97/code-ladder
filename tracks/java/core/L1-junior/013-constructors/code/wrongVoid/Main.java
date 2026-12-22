public class Main {
    public static void main(String[] args) {
        System.out.println(new Counter().value);
    }
}

class Counter {
    int value;

    void Counter() {
        value = 10;
    }
}
