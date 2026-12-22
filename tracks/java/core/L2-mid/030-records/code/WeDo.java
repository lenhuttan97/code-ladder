public class WeDo {
    record DateRange(int from, int to) {
        DateRange {
            if (from > to) {
                throw new IllegalArgumentException(from + " đứng sau " + to);
            }
        }

        int days() {
            return to - from + 1;
        }

        boolean overlaps(DateRange other) {
            return from <= other.to && other.from <= to;
        }
    }

    public static void main(String[] args) {
        DateRange trip = new DateRange(3, 7);
        System.out.println(trip.days() + " " + trip.overlaps(new DateRange(7, 9)) + " " + trip.overlaps(new DateRange(8, 9)));
    }
}
