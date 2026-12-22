public class Main {
    public static void main(String[] args) {
        ScoreBoard board = new ScoreBoard();
        board.add(8);
        int[] copy = board.getScores();
        copy[0] = 0;
        System.out.println(board.getScores()[0]);
    }
}
