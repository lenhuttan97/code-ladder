public class Main {
    public static void main(String[] args) {
        Playlist focus = new Playlist();
        focus.name = "Tập trung";
        focus.add(200);
        focus.add(250);

        Playlist empty = new Playlist();
        System.out.println(focus.name + ": " + focus.count + " bài, " + focus.minutes() + " phút");
        System.out.println(empty.name + ": " + empty.count + " bài");
    }
}
