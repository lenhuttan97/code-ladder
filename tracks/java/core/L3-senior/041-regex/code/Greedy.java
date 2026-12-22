public class Greedy {
    public static void main(String[] args) {
        String html = "<b>một</b> và <b>hai</b>";
        System.out.println(html.replaceAll("<b>(.*)</b>", "[$1]"));
        System.out.println(html.replaceAll("<b>(.*?)</b>", "[$1]"));
        System.out.println(html.replaceAll("<b>([^<]*)</b>", "[$1]"));
    }
}
