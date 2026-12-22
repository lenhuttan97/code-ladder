import java.util.Map;
import java.util.Optional;

/** Authorization lives next to the data, so no caller can forget it. */
class Orders {
    record User(String name, boolean support) {}

    record Order(int id, String owner, String address) {}

    private final Map<Integer, Order> orders;

    Orders(Map<Integer, Order> orders) {
        this.orders = Map.copyOf(orders);
    }

    /** Wrong: being logged in is not the same as being allowed. */
    Optional<Order> findUnsafe(int id) {
        return Optional.ofNullable(orders.get(id));
    }

    /** The same empty answer for "does not exist" and "not yours". */
    Optional<Order> find(User user, int id) {
        return findUnsafe(id).filter(order -> user.support() || order.owner().equals(user.name()));
    }
}
