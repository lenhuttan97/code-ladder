public class Main {
    public static void main(String[] args) {
        Product pen = new Product("Bút", 5000);
        System.out.println(pen.changePrice(6000));
        System.out.println(pen.changePrice(-1));
        System.out.println(pen.getPrice());
    }
}
