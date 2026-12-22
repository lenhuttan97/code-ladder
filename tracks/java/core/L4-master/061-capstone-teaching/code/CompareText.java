public class CompareText {
    public static void main(String[] args) {
        String typed = new StringBuilder("te").append("a").toString();
        System.out.println(typed + " == tea:      " + (typed == "tea"));
        System.out.println(typed + ".equals(tea): " + typed.equals("tea"));
    }
}
