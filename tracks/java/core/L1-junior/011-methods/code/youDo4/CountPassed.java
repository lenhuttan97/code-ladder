public class CountPassed {
    public static void main(String[] args) {
        int[] scores = {4, 5, 7, 9};
        System.out.println(countPassed(scores, 5));
        System.out.println(countPassed(scores, 8));
    }

    static int countPassed(int[] scores, int passMark) {
        int count = 0;
        for (int score : scores) {
            if (score >= passMark) {
                count++;
            }
        }
        return count;
    }
}
