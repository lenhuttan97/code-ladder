public class Main {
    public static void main(String[] args) {
        System.out.println(new FreeShipOver("Huế", 500_000).fee(4));
        System.out.println(new FreeShipOver("Huế", 100_000).fee(4));
    }
}
