public class Main {
    public static void main(String[] args) {
        SmartWatch watch = new SmartWatch();
        showTime(watch);
        showSteps(watch);
    }

    static void showTime(Clock clock) {
        System.out.println(clock.time());
    }

    static void showSteps(StepCounter counter) {
        System.out.println(counter.steps());
    }
}

interface Clock {
    String time();
}

interface StepCounter {
    int steps();
}

class SmartWatch implements Clock, StepCounter {
    @Override
    public String time() {
        return "08:30";
    }

    @Override
    public int steps() {
        return 4200;
    }
}
