public class ScoreReport {
    public static void main(String[] args) {
        double average = average(new int[] {8, 9, 8});
        System.out.printf("%.2f %s%n", average, rank(average));
        System.out.println(average(new int[0]));
    }

    static double average(int[] scores) {
        if (scores.length == 0) {
            return 0;
        }
        int sum = 0;
        for (int score : scores) {
            sum += score;
        }
        return (double) sum / scores.length;
    }

    static String rank(double average) {
        if (average >= 8) {
            return "Giỏi";
        }
        return "Khá";
    }
}
