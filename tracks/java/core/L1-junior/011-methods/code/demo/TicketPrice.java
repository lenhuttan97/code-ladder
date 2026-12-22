public class TicketPrice {
    public static void main(String[] args) {
        System.out.println("Trẻ em: " + ticketPrice(5));
        System.out.println("Người lớn: " + ticketPrice(30));
        System.out.println("Người lớn, suất 3D: " + ticketPrice(30, 120000));

        int total = ticketPrice(5) + ticketPrice(30);
        printTotal(total);
    }

    static int ticketPrice(int age) {
        return ticketPrice(age, 80000);
    }

    static int ticketPrice(int age, int basePrice) {
        if (age < 6) {
            return 0;
        }
        if (age >= 60) {
            return basePrice / 2;
        }
        return basePrice;
    }

    static void printTotal(int total) {
        System.out.println("Tổng: " + total + " đồng");
    }
}
