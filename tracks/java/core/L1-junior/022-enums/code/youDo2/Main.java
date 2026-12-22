public class Main {
    public static void main(String[] args) {
        System.out.println(Level.of(9));
        System.out.println(Level.of(6.5));
        System.out.println(Level.of(3));
    }
}

enum Level {
    EXCELLENT(8), GOOD(6.5), AVERAGE(5), WEAK(0);

    private final double minScore;

    Level(double minScore) {
        this.minScore = minScore;
    }

    static Level of(double score) {
        for (Level level : values()) {
            if (score >= level.minScore) {
                return level;
            }
        }
        return WEAK;
    }
}
