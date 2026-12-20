public class SearchArray {
    public static void main(String[] args) {
        int[] numbers = {1, 3, 7, 9};
        boolean found = false;
        for (int x : numbers) {
            if (x == 7) {
                found = true;
            }
        }
        System.out.println(found);
    }
}
