public class Main {
    public static void main(String[] args) {
        System.out.println(new Savings().interest());
    }
}

class Account {
    private long balance = 1000;
}

class Savings extends Account {
    long interest() {
        return balance / 100;
    }
}
