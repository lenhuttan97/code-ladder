public class Main {
    public static void main(String[] args) {
        ParkingLot lot = new ParkingLot(2);
        lot.park(new Vehicle("A", 5_000));
        lot.park(new Vehicle("B", 5_000));
        System.out.println(lot.park(new Vehicle("C", 5_000)));
        System.out.println(lot.totalFee(2));
    }
}
