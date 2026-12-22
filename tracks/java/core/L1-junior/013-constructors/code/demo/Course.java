class Course {
    String title;
    int maxStudents;
    int enrolled;

    Course(String title, int maxStudents) {
        if (maxStudents <= 0) {
            throw new IllegalArgumentException("Số chỗ phải lớn hơn 0: " + maxStudents);
        }
        this.title = title;
        this.maxStudents = maxStudents;
    }

    Course(String title) {
        this(title, 30);
    }

    int seatsLeft() {
        return maxStudents - enrolled;
    }
}
