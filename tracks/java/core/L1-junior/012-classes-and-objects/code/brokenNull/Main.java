public class Main {
    public static void main(String[] args) {
        Student[] students = new Student[2];
        students[0].study();
    }
}

class Student {
    int hours;

    void study() {
        hours++;
    }
}
