public class Main {
    public static void main(String[] args) {
        Catalog catalog = new Catalog();
        catalog.add(new Item("B1", "Java cơ bản"));
        catalog.add(new Item("B2", "SQL cơ bản"));
        catalog.add(new Magazine("M1", "Tạp chí Java"));
        System.out.println("Trùng mã: " + catalog.add(new Item("B1", "Cuốn khác")));

        System.out.println("Mượn B1: " + catalog.borrow("B1"));
        System.out.println("Mượn B1 lần nữa: " + catalog.borrow("B1"));
        System.out.println("Mượn X9: " + catalog.borrow("X9"));
        System.out.println(catalog.search("java"));

        System.out.println("Phí sách giữ 16 ngày: " + catalog.find("B1").lateFee(16));
        System.out.println("Phí tạp chí giữ 16 ngày: " + catalog.find("M1").lateFee(16));
    }
}
