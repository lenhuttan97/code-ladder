public class Availability {
    static double chain(double each, int services) {
        return Math.pow(each, services);
    }

    public static void main(String[] args) {
        for (int services : new int[] {1, 5, 20}) {
            double up = chain(0.999, services);
            System.out.printf("%2d services in a chain: %.2f%% up, %.0f minutes down a month%n",
                    services, up * 100, (1 - up) * 30 * 24 * 60);
        }
    }
}
