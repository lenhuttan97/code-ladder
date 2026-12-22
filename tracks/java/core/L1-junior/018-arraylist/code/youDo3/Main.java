public class Main {
    public static void main(String[] args) {
        ParkingLot lot = new ParkingLot();
        lot.park("A");
        lot.park("B");
        lot.leave("A");
        System.out.println(lot.isParked("A"));
        System.out.println(lot.isParked("B"));
    }
}
