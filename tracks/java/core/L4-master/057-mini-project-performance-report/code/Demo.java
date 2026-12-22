import java.util.List;

public class Demo {
    public static void main(String[] args) {
        Invoice first = new Invoice(1, "Lan", 100);
        System.out.print(new SlowExporter().export(List.of(first, new Invoice(2, "Minh", 50), first)));
    }
}
