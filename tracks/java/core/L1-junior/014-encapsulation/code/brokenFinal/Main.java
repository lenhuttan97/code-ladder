public class Main {
    public static void main(String[] args) {
        new Course("Git").rename("Git nâng cao");
    }
}

class Course {
    private final String title;

    Course(String title) {
        this.title = title;
    }

    void rename(String newTitle) {
        title = newTitle;
    }
}
