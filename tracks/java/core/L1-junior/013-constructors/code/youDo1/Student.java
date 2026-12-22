class Student {
    String name;
    int age;

    Student(String name, int age) {
        this.name = name;
        this.age = age;
    }

    String introduce() {
        return name + ", " + age + " tuổi";
    }
}
