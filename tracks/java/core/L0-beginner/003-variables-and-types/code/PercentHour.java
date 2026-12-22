public class PercentHour {
    public static void main(String[] args) {
        int minute = 59;
        System.out.print("Phần trăm giờ đã qua (số nguyên): ");
        System.out.println(minute * 100 / 60);
        System.out.print("Phần trăm giờ đã qua (số thực): ");
        System.out.println(minute * 100.0 / 60);
    }
}
