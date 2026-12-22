public class Main {
    public static void main(String[] args) {
        System.out.println(average("8,x,7"));
    }

    static double average(String line) {
        double sum = 0;
        String[] parts = line.split(",");
        for (String part : parts) {
            sum += Integer.parseInt(part);
        }
        return sum / parts.length;
    }
}
