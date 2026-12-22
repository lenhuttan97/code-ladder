public class ClassLoading {
    static class Settings {
        static final String NAME = "shop";
        static final Object LOCK = new Object();

        static {
            System.out.println("  Settings is initialized");
        }
    }

    public static void main(String[] args) {
        System.out.println("read a compile-time constant: " + Settings.NAME);
        System.out.println("declare a variable");
        Settings settings;
        System.out.println("read a normal static field:");
        Object lock = Settings.LOCK;
        System.out.println("read it again: " + (lock == Settings.LOCK));

        System.out.println("String is loaded by " + String.class.getClassLoader());
        System.out.println("this class is loaded by " + ClassLoading.class.getClassLoader().getName());
        System.out.println("its parent is " + ClassLoading.class.getClassLoader().getParent().getName());
    }
}
