import java.util.List;

public class WeDo {
    record Line(String product, int quantity, int unitPrice, int costPrice) {}
    record Order(long id, List<Line> lines, String internalNote) {}

    record LineResponse(String product, int quantity, int total) {
        static LineResponse from(Line line) {
            return new LineResponse(line.product(), line.quantity(), line.quantity() * line.unitPrice());
        }
    }

    record OrderResponse(long id, List<LineResponse> lines, int total) {
        static OrderResponse from(Order order) {
            List<LineResponse> lines = order.lines().stream().map(LineResponse::from).toList();
            return new OrderResponse(order.id(), lines, lines.stream().mapToInt(LineResponse::total).sum());
        }
    }

    public static void main(String[] args) {
        Order order = new Order(7, List.of(new Line("pen", 2, 5, 3), new Line("book", 1, 30, 20)), "khách khó tính");
        System.out.println(OrderResponse.from(order));
    }
}
