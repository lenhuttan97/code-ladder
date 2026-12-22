public class Main {
    public static void main(String[] args) {
        TrafficLight light = TrafficLight.GREEN;
        int total = 0;
        for (int i = 0; i < 3; i++) {
            System.out.println(light + " " + light.getSeconds() + " giây");
            total += light.getSeconds();
            light = light.next();
        }
        System.out.println("Một vòng: " + total + " giây, quay về " + light);
    }
}
