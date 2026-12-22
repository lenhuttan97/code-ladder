public class Main {
    public static void main(String[] args) {
        LoanDesk desk = new LoanDesk();
        desk.lend("B1", "Lan");
        System.out.println(desk.lend("B1", "Minh"));
        System.out.println(desk.borrowerOf("B1"));
        desk.giveBack("B1");
        System.out.println(desk.borrowerOf("B1"));
    }
}
