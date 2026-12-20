public class Invoice {
    public static void main(String[] args) {
        final double VAT = 0.08;
        double bookPrice = 120000;
        double penPrice = 15000;
        double total = bookPrice + penPrice;
        double tax = total * VAT;
        double amountDue = total + tax;
        System.out.println("Tiền sách: " + bookPrice);
        System.out.println("Tiền bút: " + penPrice);
        System.out.println("Tổng tiền hàng: " + total);
        System.out.println("Thuế VAT: " + tax);
        System.out.println("Tiền phải trả: " + amountDue);
    }
}
