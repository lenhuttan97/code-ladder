public class Main {
    public static void main(String[] args) {
        int count = 0;
        for (Weekday day : Weekday.values()) {
            if (day.isWeekend()) {
                count++;
            }
        }
        System.out.println(count);
    }
}

enum Weekday {
    MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY;

    boolean isWeekend() {
        return this == SATURDAY || this == SUNDAY;
    }
}
