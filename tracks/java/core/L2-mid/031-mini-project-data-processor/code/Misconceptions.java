import java.util.List;

public class Misconceptions {
    public static void main(String[] args) {
        int quantity = 100_000;
        int price = 100_000;
        System.out.println("nhân int bị tràn: " + quantity * price);
        System.out.println("ép kiểu quá muộn: " + (long) (quantity * price));
        System.out.println("ép kiểu trước:    " + (long) quantity * price);

        System.out.println("split bỏ cột trống ở cuối: " + "a,b,,".split(",").length
                + ", thêm -1: " + "a,b,,".split(",", -1).length);

        List<String> lines = List.of("5", "x", "7");
        int sum = 0;
        for (String line : lines) {
            try {
                sum += Integer.parseInt(line);
            } catch (NumberFormatException ignored) {
            }
        }
        System.out.println("tổng im lặng thiếu một dòng: " + sum);
    }
}
