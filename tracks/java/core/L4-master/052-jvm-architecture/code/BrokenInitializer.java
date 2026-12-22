public class BrokenInitializer {
    static class Config {
        static final int PORT = Integer.parseInt("eighty");
    }

    public static void main(String[] args) {
        try {
            System.out.println(Config.PORT);
        } catch (ExceptionInInitializerError error) {
            System.out.println("first time:  " + error.getCause());
        }
        System.out.println(Config.PORT);
    }
}
