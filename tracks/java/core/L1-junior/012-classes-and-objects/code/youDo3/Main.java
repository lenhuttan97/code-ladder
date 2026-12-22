public class Main {
    public static void main(String[] args) {
        Lamp lamp = new Lamp();
        System.out.println(lamp.status());
        lamp.toggle();
        System.out.println(lamp.status());
        lamp.toggle();
        System.out.println(lamp.status());
    }
}
