public class MisconceptionSingleton {
    static class Settings {
        static final Settings INSTANCE = new Settings();
        String currency = "VND";
    }

    static String price(int amount) {
        return amount + " " + Settings.INSTANCE.currency;
    }

    static void testExport() {
        Settings.INSTANCE.currency = "USD";
        System.out.println("test 1: " + price(5));
    }

    static void testLocal() {
        System.out.println("test 2: " + price(5) + ", expected 5 VND");
    }

    public static void main(String[] args) {
        testExport();
        testLocal();
    }
}
