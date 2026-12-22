public class Main {
    public static void main(String[] args) {
        System.out.println(new Truck().fee(2));
    }
}

class Vehicle {
    int fee(int hours) {
        return 5_000 * hours;
    }
}

class Truck extends Vehicle {
    @Override
    int fee(long hours) {
        return 20_000 * (int) hours;
    }
}
