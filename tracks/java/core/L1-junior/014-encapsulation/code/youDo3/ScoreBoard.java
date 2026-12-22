public class ScoreBoard {
    private final int[] scores = new int[3];
    private int count;

    public boolean add(int score) {
        if (count == scores.length) {
            return false;
        }
        scores[count] = score;
        count++;
        return true;
    }

    public int[] getScores() {
        return scores.clone();
    }
}
