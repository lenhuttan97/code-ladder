public class BytecodeDemo {
  static int cong(int a, int b) {
    return a + b;
  }

  static int tong(int n) {
    int s = 0;
    for (int i = 1; i <= n; i++) {
      s += i;
    }
    return s;
  }

  public static void main(String[] a) {
    int x = 10;
    int y = 32;
    int c = cong(x, y);
    int t = tong(5);
    System.out.println("tong: " + t);
    System.out.println("x+y: " + c);
    String os = System.getProperty(
        "os.name");
    String jv = System.getProperty(
        "java.version");
    System.out.println("OS: " + os);
    System.out.println("Java: " + jv);
    System.out.println("Chay JVM!");
    System.out.println("Xong!");
  }
}
