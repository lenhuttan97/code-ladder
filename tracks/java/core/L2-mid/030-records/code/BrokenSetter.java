public class BrokenSetter {
    record Product(String name, int price) {
        void discount() {
            price = price - 1;
        }
    }
}
