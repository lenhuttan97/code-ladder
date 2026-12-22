public class Main {
    public static void main(String[] args) {
        ScoreBoard board = new ScoreBoard();
        board.getScores()[0] = -99;
        System.out.println(board.getScores()[0]);
    }
}

class ScoreBoard {
    private final int[] scores = {8, 9};

    int[] getScores() {
        return scores;
    }
}
