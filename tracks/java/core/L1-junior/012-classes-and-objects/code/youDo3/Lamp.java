class Lamp {
    boolean on;

    void toggle() {
        on = !on;
    }

    String status() {
        return on ? "sáng" : "tắt";
    }
}
