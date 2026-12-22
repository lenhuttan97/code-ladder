public class DiscountCalc {
    public static void main(String[] args) {
        int price = 100000;
        int discountPercent = 20;
        int discount = price * discountPercent / 100;
        int finalPrice = price - discount;
        System.out.println("Tiền giảm: " + discount);
        System.out.println("Giá sau giảm: " + finalPrice);
    }
}
