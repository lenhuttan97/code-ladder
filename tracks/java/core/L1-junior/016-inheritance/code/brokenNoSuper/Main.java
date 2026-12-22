public class Main {
    public static void main(String[] args) {
        System.out.println(new Truck("51C-222").plate);
    }
}

class Vehicle {
    String plate;

    Vehicle(String plate) {
        this.plate = plate;
    }
}

class Truck extends Vehicle {
    Truck(String plate) {
    }
}
