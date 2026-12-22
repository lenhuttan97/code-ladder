public class Main {
    public static void main(String[] args) {
        Worker[] workers = {
            new Worker("Lan", 9_000_000),
            new HourlyWorker("Minh", 40_000, 100),
            new Volunteer("Hoa")
        };
        for (Worker worker : workers) {
            System.out.println(worker.name + ": " + worker.pay());
        }
    }
}

class Worker {
    final String name;
    final long base;

    Worker(String name, long base) {
        this.name = name;
        this.base = base;
    }

    long pay() {
        return base;
    }
}

class HourlyWorker extends Worker {
    private final int hours;

    HourlyWorker(String name, long base, int hours) {
        super(name, base);
        this.hours = hours;
    }

    @Override
    long pay() {
        return base * hours;
    }
}

class Volunteer extends Worker {
    Volunteer(String name) {
        super(name, 0);
    }
}
