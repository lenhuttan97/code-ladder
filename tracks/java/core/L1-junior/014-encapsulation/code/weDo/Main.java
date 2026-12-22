public class Main {
    public static void main(String[] args) {
        Thermostat room = new Thermostat(28);
        room.change(1);
        System.out.println(room.getTarget());
        room.change(10);
        System.out.println(room.getTarget());
        System.out.println(new Thermostat(-3).getTarget());
    }
}
