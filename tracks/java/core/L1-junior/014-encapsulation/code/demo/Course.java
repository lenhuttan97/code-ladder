public class Course {
    private final String title;
    private final int maxStudents;
    private int enrolled;

    public Course(String title, int maxStudents) {
        if (maxStudents <= 0) {
            throw new IllegalArgumentException("Số chỗ phải lớn hơn 0");
        }
        this.title = title;
        this.maxStudents = maxStudents;
    }

    public boolean enroll() {
        if (isFull()) {
            return false;
        }
        enrolled++;
        return true;
    }

    public boolean isFull() {
        return enrolled == maxStudents;
    }

    public String getTitle() {
        return title;
    }

    public int getEnrolled() {
        return enrolled;
    }
}
