public class AddBonus {
    public static void main(String[] args) {
        int score = 7;
        addBonus(score);
        System.out.println(score);

        int[] scores = {7};
        addBonus(scores);
        System.out.println(scores[0]);
    }

    static void addBonus(int score) {
        score = score + 1;
    }

    static void addBonus(int[] scores) {
        scores[0] = scores[0] + 1;
    }
}
