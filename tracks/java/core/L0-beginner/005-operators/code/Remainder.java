public class Remainder {
    public static void main(String[] args) {
        int minutes = 125;
        int hours = minutes / 60;
        int leftover = minutes % 60;
        System.out.println(hours + " gio " + leftover + " phut");
    }
}
