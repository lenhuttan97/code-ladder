public class Thermostat {
    private int target;

    public Thermostat(int target) {
        this.target = clamp(target);
    }

    public void change(int delta) {
        target = clamp(target + delta);
    }

    public int getTarget() {
        return target;
    }

    private static int clamp(int value) {
        return Math.max(16, Math.min(30, value));
    }
}
