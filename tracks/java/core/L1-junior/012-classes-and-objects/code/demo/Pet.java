class Pet {
    String name;
    int age;
    double weight;

    void birthday() {
        age++;
    }

    boolean needsDiet(double maxWeight) {
        return weight > maxWeight;
    }

    String describe() {
        return name + ", " + age + " tuổi, " + weight + " kg";
    }
}
