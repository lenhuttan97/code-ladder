public enum TrafficLight {
    GREEN(30), YELLOW(3), RED(25);

    private final int seconds;

    TrafficLight(int seconds) {
        this.seconds = seconds;
    }

    public TrafficLight next() {
        return switch (this) {
            case GREEN -> YELLOW;
            case YELLOW -> RED;
            case RED -> GREEN;
        };
    }

    public int getSeconds() {
        return seconds;
    }
}
