public class CompareNumbers {
    public static void main(String[] args) {
        Integer smallA = 100;
        Integer smallB = 100;
        Integer bigA = 1000;
        Integer bigB = 1000;
        System.out.println("100 == 100:       " + (smallA == smallB));
        System.out.println("1000 == 1000:     " + (bigA == bigB));
        System.out.println("equals:           " + bigA.equals(bigB));
    }
}
