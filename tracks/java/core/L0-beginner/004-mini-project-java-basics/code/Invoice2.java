public class Invoice2 {
    public static void main(String[] args) {
        final double VAT = 0.08;
        double bookPrice = 120000;
        double penPrice = 15000;
        double paperPrice = 30000;
        double total = bookPrice + penPrice + paperPrice;
        double tax = total * VAT;
        double amountDue = total + tax;
        System.out.println("Tổng tiền hàng: " + total);
        System.out.println("Tiền phải trả: " + amountDue);
    }
}
