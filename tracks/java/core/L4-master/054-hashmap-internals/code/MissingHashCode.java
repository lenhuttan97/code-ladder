import java.util.HashMap;
import java.util.Map;

@SuppressWarnings("overrides")
public class MissingHashCode {
    static class Seat {
        final int number;

        Seat(int number) {
            this.number = number;
        }

        @Override
        public boolean equals(Object other) {
            return other instanceof Seat seat && seat.number == number;
        }
    }

    record RecordSeat(int number) {}

    public static void main(String[] args) {
        Map<Object, String> guests = new HashMap<>();
        guests.put(new Seat(7), "Lan");
        guests.put(new RecordSeat(7), "Minh");
        System.out.println("equal: " + new Seat(7).equals(new Seat(7)));
        System.out.println("class without hashCode: " + guests.get(new Seat(7)));
        System.out.println("record: " + guests.get(new RecordSeat(7)));
    }
}
