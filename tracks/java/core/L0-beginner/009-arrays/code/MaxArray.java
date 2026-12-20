public class MaxArray {
    public static void main(String[] args) {
        int[] scores = {85, 72, 90, 68, 77};
        int max = scores[0];
        for (int i = 1; i < scores.length; i++) {
            if (scores[i] > max) {
                max = scores[i];
            }
        }
        System.out.println("Điểm cao nhất: " + max);
    }
}
