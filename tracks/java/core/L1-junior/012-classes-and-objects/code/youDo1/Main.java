public class Main {
    public static void main(String[] args) {
        Book story = new Book();
        story.title = "Truyện ngắn";
        story.pages = 120;
        Book novel = new Book();
        novel.title = "Tiểu thuyết";
        novel.pages = 450;
        System.out.println(story.isLong());
        System.out.println(novel.isLong());
    }
}
